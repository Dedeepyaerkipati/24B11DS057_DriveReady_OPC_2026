"""LangGraph supervisor, shared state and routing for SmartPharm AI Day 8."""
from __future__ import annotations

import json
import logging
from typing import Literal

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field
from typing_extensions import TypedDict

from agents import (
    decline_request,
    inventory_and_expiry,
    patient_support,
    pharmacist_approval,
    pharmacy_operations,
)
from tools import llm

log = logging.getLogger("smartpharm")


class TeamState(TypedDict, total=False):
    message: str                 # app writes; supervisor and specialist agents read
    reply: str                   # specialist agent writes; app reads
    service_request: dict        # patient_support writes; approval and operations read
    inventory_report: str        # inventory agent writes; app reads
    approved: bool               # pharmacist_approval writes; supervisor reads
    request_record: dict         # operations writes; app reads
    done: list[str]              # agents append their completion name; supervisor reads
    next: str                    # supervisor writes; routing edge reads


class SupervisorDecision(BaseModel):
    next: Literal["support", "inventory", "FINISH"] = Field(
        description="Choose support for customer questions/refill requests, inventory for stock/expiry checks, or FINISH only when done"
    )
    reason: str = Field(description="One short reason for the routing decision")


SUPERVISOR_PROMPT = """You are the SmartPharm AI workforce supervisor.
Choose exactly one next worker based on the latest customer or pharmacy-owner message.
- support: customer service questions, pharmacy policy questions, or customer refill requests.
- inventory: medicine availability, stock quantity, low-stock reports, reorder checks, or expiry reports.
- FINISH: only if the request has already been handled.
Do not answer the customer yourself. Do not give medical advice. Use only the allowed choices.
A customer refill request must be reviewed by a pharmacist before it can be recorded.
"""

decider = llm.with_structured_output(SupervisorDecision)


def supervisor(state: TeamState) -> dict:
    """Apply deterministic workflow rules first, then ask the model to classify new work."""
    done = state.get("done", [])

    # Safety-critical routes are fixed in code, not left to model judgement.
    if state.get("service_request") and "approved" not in state:
        next_step, reason = "pharmacist_approval", "refill request requires pharmacist review"
    elif "approved" in state and state["approved"] and "operations" not in done:
        next_step, reason = "operations", "pharmacist approved request recording"
    elif "approved" in state and not state["approved"] and "decline" not in done:
        next_step, reason = "decline", "pharmacist did not approve request recording"
    elif any(name in done for name in ("support", "inventory", "operations", "decline")):
        next_step, reason = "FINISH", "the assigned task has been handled"
    else:
        message = state.get("message", "")
        message_lower = message.lower()
        inventory_terms = (
            "inventory", "stock", "available", "availability", "low-stock",
            "low stock", "reorder", "expiry", "expiring", "near expiry",
        )
        if any(term in message_lower for term in inventory_terms):
            next_step, reason = "inventory", "message asks about medicine stock or expiry"
        else:
            summary = {
                "message": message,
                "done": done,
                "has_service_request": bool(state.get("service_request")),
            }
            decision = decider.invoke([
                ("system", SUPERVISOR_PROMPT),
                ("human", json.dumps(summary, ensure_ascii=False)),
            ])
            next_step, reason = decision.next, decision.reason
            # A new request should be handled, not prematurely finished by the model.
            if next_step == "FINISH" and not done:
                next_step, reason = "support", "safe default for a new customer request"

    log.info("supervisor -> %s (%s)", next_step, reason)
    return {"next": next_step}


def route(state: TeamState) -> str:
    return state["next"]


builder = StateGraph(TeamState)
builder.add_node("supervisor", supervisor)
builder.add_node("support", patient_support)
builder.add_node("inventory", inventory_and_expiry)
builder.add_node("pharmacist_approval", pharmacist_approval)
builder.add_node("operations", pharmacy_operations)
builder.add_node("decline", decline_request)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "support": "support",
        "inventory": "inventory",
        "pharmacist_approval": "pharmacist_approval",
        "operations": "operations",
        "decline": "decline",
        "FINISH": END,
    },
)

# Every worker reports back to the supervisor. The supervisor controls termination.
for worker in ("support", "inventory", "pharmacist_approval", "operations", "decline"):
    builder.add_edge(worker, "supervisor")

graph = builder.compile(checkpointer=InMemorySaver())
