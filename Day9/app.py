"""Terminal app for the SmartPharm AI multi-agent supervisor workflow."""
from __future__ import annotations

import logging
import uuid

from langgraph.errors import GraphRecursionError
from langgraph.types import Command

# Never include secrets or customer details in log messages.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

from team import graph  # noqa: E402  (load after logging is configured)


def main() -> None:
    print("\nSmartPharm AI — Day 8 multi-agent supervisor demo")
    print("Use fictional demo data. Type 'quit' to stop.")
    print("Examples:")
    print("  What are your pharmacy hours?")
    print("  Is paracetamol 500 mg available?")
    print("  Owner: show low-stock medicines and medicines expiring in 30 days.")
    print("  I am Anu. I want a refill of metformin 500 mg.\n")

    while True:
        message = input("You: ").strip()
        if message.lower() in {"quit", "exit"}:
            print("SmartPharm session ended.")
            break
        if not message:
            print("Please enter a request.")
            continue

        config = {
            "configurable": {"thread_id": str(uuid.uuid4())},
            "recursion_limit": 15,
        }
        try:
            result = graph.invoke({"message": message, "done": []}, config)

            # The graph pauses here for explicit pharmacist approval.
            while result.get("__interrupt__"):
                interrupt_value = result["__interrupt__"][0].value
                request = interrupt_value.get("request", {})
                print("\n--- PHARMACIST REVIEW REQUIRED ---")
                print(f"Request ID: {request.get('request_id', 'N/A')}")
                print(f"Customer: {request.get('customer_name', 'Not provided')}")
                print(f"Request type: {request.get('request_type', 'N/A')}")
                print(f"Medicine: {request.get('medicine_name', 'Not provided')}")
                print("Note: approval only permits recording for staff follow-up; it does not authorize dispensing.")
                decision = input("Approve recording this request? (yes/no): ").strip().lower()
                while decision not in {"yes", "y", "no", "n"}:
                    decision = input("Please enter yes or no: ").strip().lower()
                result = graph.invoke(Command(resume=decision), config)

            print("\nSmartPharm:", result.get("reply", "The workflow finished without a reply."))
            if result.get("request_record"):
                print("Saved record:", result["request_record"]["file"])
            print()

        except GraphRecursionError:
            logging.getLogger("smartpharm").warning("Workflow stopped at recursion limit")
            print("SmartPharm: This request took too many workflow steps. Please ask pharmacy staff for help.")
        except KeyboardInterrupt:
            print("\nSession stopped by user.")
            break
        except Exception:
            logging.getLogger("smartpharm").exception("Unexpected workflow error")
            print("SmartPharm: Something went wrong. Please ask pharmacy staff for help.")


if __name__ == "__main__":
    main()
