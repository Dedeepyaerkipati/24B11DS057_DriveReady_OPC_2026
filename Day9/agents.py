    model=llm,
    tools=[search_pharmacy_faq],
    system_prompt=(
        "You are the SmartPharm Patient Support Agent. Answer general pharmacy service and store-policy questions "
        "using search_pharmacy_faq; do not invent policies. You may collect a customer's refill request, but never "
        "diagnose, prescribe, recommend a dose, change treatment, or promise dispensing. Explain that refill requests "
        "must be reviewed by a pharmacist. Keep replies clear and brief. If a question needs medical judgement, direct "
        "the customer to the pharmacist."
    ),
)

inventory_agent = create_agent(
    model=llm,
    tools=[get_medicine_stock, get_low_stock_medicines, get_near_expiry_medicines],
    system_prompt=(
        "You are the SmartPharm Inventory and Expiry Agent. Use the supplied tools for all stock and expiry facts; "
        "never guess quantities or dates. Report that the data is fictional demo inventory. For customer availability "
        "questions, say staff must physically verify stock before confirming. Do not recommend medicine choices, "
        "dosages, substitutions, or treatment. For owner requests, summarize low-stock and near-expiry items clearly."
    ),
)

refill_extractor = llm.with_structured_output(RefillRequestExtraction)


def _message_text(result: dict) -> str:
    messages = result.get("messages", [])
    if not messages:
        return "I could not prepare a response. Please ask the pharmacist for help."
    content = getattr(messages[-1], "content", "")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            str(part.get("text", "")) if isinstance(part, dict) else str(part)
            for part in content
        ).strip()
    return str(content)


def patient_support(state: dict) -> dict:
    """Answer a customer service question and extract a complete refill request when present."""
    message = state["message"]
    result = support_agent.invoke({"messages": [{"role": "user", "content": message}]})
    reply = _message_text(result)
    update: dict = {
        "reply": reply,
        "done": state.get("done", []) + ["support"],
    }

    lower = message.lower()
    refill_hints = ("refill", "repeat prescription", "repeat medicine", "repeat supply")
    if any(hint in lower for hint in refill_hints):
        extracted = refill_extractor.invoke(message)
        if extracted.is_refill_request:
            customer_name = (extracted.customer_name or "").strip()
            medicine_name = (extracted.medicine_name or "").strip()
            missing = []
            if not customer_name:
                missing.append("your name")
            if not medicine_name:
                missing.append("the medicine name and strength")
            if missing:
                update["reply"] = "To prepare the request for pharmacist review, please provide " + " and ".join(missing) + "."
            else:
                service_request = {
                    "request_id": f"SP-{uuid.uuid4().hex[:8].upper()}",
                    "customer_name": customer_name,
                    "request_type": "refill_request",
                    "medicine_name": medicine_name,
                    "customer_note": extracted.customer_note,
                }
                update["service_request"] = service_request
                update["reply"] = (
                    f"I have prepared refill request {service_request['request_id']} for "
                    f"{customer_name}. It will be sent to the pharmacist for review. "
                    "This is not a confirmation that the medicine will be dispensed."
                )
    log.info("patient_support completed; refill_request_prepared=%s", "service_request" in update)
    return update


def inventory_and_expiry(state: dict) -> dict:
    """Use inventory tools to answer stock, low-stock and expiry requests."""
    result = inventory_agent.invoke({"messages": [{"role": "user", "content": state["message"]}]})
    reply = _message_text(result)
    log.info("inventory_agent completed an inventory lookup/report")
    return {
        "reply": reply,
        "inventory_report": reply,
        "done": state.get("done", []) + ["inventory"],
    }


def pharmacist_approval(state: dict) -> dict:
    """Pause the graph until the pharmacist approves or rejects recording the request."""
    request = state["service_request"]
    decision = interrupt({
        "question": "Pharmacist review required. Approve recording this service request?",
        "request": request,
        "warning": "Approval records a request for staff follow-up only; it does not authorize dispensing or change treatment.",
    })
    approved = str(decision).strip().lower() in {"yes", "y", "approve", "approved"}
    log.info("pharmacist_approval completed; approved=%s", approved)
    return {"approved": approved, "done": state.get("done", []) + ["pharmacist_approval"]}


def pharmacy_operations(state: dict) -> dict:
    """Record only a pharmacist-approved service request; never dispense medicine."""
    request = state["service_request"]
    saved_path = save_approved_request(request)
    log.info("pharmacy_operations saved an approved service request")
    return {
        "request_record": {
            "request_id": request["request_id"],
            "status": "approved_for_staff_review",
            "file": saved_path,
        },
        "reply": (
            f"Request {request['request_id']} has been recorded for pharmacy staff follow-up. "
            "A pharmacist must complete the clinical and prescription checks before any dispensing decision."
        ),
        "done": state.get("done", []) + ["operations"],
    }

def decline_request(state: dict) -> dict:
    """Finish safely when the pharmacist does not approve request recording."""
    log.info("Pharmacist declined the service request")

    return {
        "approved": False,
        "reply": (
            "The pharmacist did not approve recording this request. "
            "Please contact the pharmacy staff for further assistance."
        ),
        "done": state.get("done", []) + ["decline"],
    }