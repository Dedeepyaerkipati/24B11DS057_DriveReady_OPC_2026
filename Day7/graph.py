from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, save_approved_request


class PharmacyRequest(BaseModel):
    """A draft request extracted from a customer's message; not a prescription."""
    customer_name: str = Field(
        description="Customer name only if explicitly stated; otherwise write Unknown."
    )
    request_type: Literal[
        "refill_request",
        "medicine_availability",
        "order_status",
        "other",
    ] = Field(description="Classify the customer's pharmacy request.")
    medicine_name: str = Field(
        description="Medicine name only if explicitly stated; otherwise write Not specified."
    )
    quantity: str = Field(
        description="Quantity only if explicitly stated; otherwise write Not specified."
    )
    customer_note: str = Field(
        description="Short factual summary. Do not add medical advice or infer dosage."
    )


class PharmacyState(TypedDict, total=False):
    message: str
    request_id: str
    request: dict
    pharmacist_approved: bool
    reply: str


extractor = llm.with_structured_output(PharmacyRequest)


def patient_support_agent(state: PharmacyState) -> dict:
    """Prepare a structured draft from the customer's words."""
    prompt = (
        "Extract a pharmacy service request from the message below. "
        "Use only facts explicitly stated by the customer. "
        "Do not diagnose, recommend medicines, infer dosage, infer quantity, "
        "or decide whether a refill is clinically appropriate. "
        "If a field is absent, use the schema's specified unknown value. "
        "This is only a draft for pharmacist review.\n\n"
        f"Customer message: {state['message']}"
    )
    draft = extractor.invoke(prompt)
    request = draft.model_dump()
    request["request_id"] = state.get("request_id", "DEMO-REQUEST")
    return {"request": request}


def pharmacist_approval(state: PharmacyState) -> dict:
    """Pause the graph and wait for an explicit pharmacist decision."""
    decision = interrupt(
        {
            "type": "PHARMACIST_APPROVAL_REQUIRED",
            "message": "Review this draft. Approve only the administrative request if appropriate.",
            "request": state["request"],
            "warning": (
                "This extraction is not a verified prescription. "
                "Check the original prescription and patient details separately. "
                "Approval here does not authorize dispensing."
            ),
        }
    )
    approved = str(decision).strip().lower() in {"yes", "y", "approve", "approved"}
    return {"pharmacist_approved": approved}


def pharmacy_operations_agent(state: PharmacyState) -> dict:
    """Record the request after pharmacist approval; do not dispense medicine."""
    save_approved_request(state["request"])
    return {
        "reply": (
            "The pharmacist-approved request was recorded for pharmacy staff review. "
            "No medicine was dispensed and no treatment was changed."
        )
    }


def rejected_request(state: PharmacyState) -> dict:
    return {
        "reply": (
            "The request was not approved and was not saved. "
            "Please contact the pharmacist for assistance."
        )
    }


def route_after_approval(state: PharmacyState) -> str:
    return "operations" if state.get("pharmacist_approved") else "rejected"


builder = StateGraph(PharmacyState)
builder.add_node("patient_support", patient_support_agent)
builder.add_node("pharmacist_approval", pharmacist_approval)
builder.add_node("pharmacy_operations", pharmacy_operations_agent)
builder.add_node("rejected", rejected_request)

builder.add_edge(START, "patient_support")
builder.add_edge("patient_support", "pharmacist_approval")
builder.add_conditional_edges(
    "pharmacist_approval",
    route_after_approval,
    {
        "operations": "pharmacy_operations",
        "rejected": "rejected",
    },
)
builder.add_edge("pharmacy_operations", END)
builder.add_edge("rejected", END)

# InMemorySaver is suitable for this classroom demo.
# A production system needs persistent checkpoint storage and access controls.
graph = builder.compile(checkpointer=InMemorySaver())
