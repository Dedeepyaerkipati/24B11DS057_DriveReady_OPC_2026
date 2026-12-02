import uuid

from langgraph.types import Command
from graph import graph


def main():
    print("\n=== SmartPharm AI | Day 7 Approval Workflow ===")
    print("Demo only: use fictional customer details.")
    print("Type 'quit' to exit.\n")

    while True:
        message = input("Customer request: ").strip()
        if message.lower() == "quit":
            print("Goodbye.")
            break
        if not message:
            print("Please enter a request.")
            continue

        thread_id = str(uuid.uuid4())
        config = {"configurable": {"thread_id": thread_id}}
        initial_state = {
            "message": message,
            "request_id": f"DEMO-{thread_id[:8].upper()}",
        }

        try:
            result = graph.invoke(initial_state, config)

            if "__interrupt__" in result:
                approval_payload = result["__interrupt__"][0].value
                request = approval_payload["request"]

                print("\n--- PHARMACIST REVIEW REQUIRED ---")
                print(f"Request ID : {request['request_id']}")
                print(f"Customer   : {request['customer_name']}")
                print(f"Type       : {request['request_type']}")
                print(f"Medicine   : {request['medicine_name']}")
                print(f"Quantity   : {request['quantity']}")
                print(f"Note       : {request['customer_note']}")
                print("\nIMPORTANT:", approval_payload["warning"])

                answer = input("\nPharmacist decision (yes/no): ").strip().lower()
                result = graph.invoke(Command(resume=answer), config)

            print("\nSmartPharm AI:", result.get("reply", "Workflow finished."))
            print("-" * 55)

        except Exception as error:
            print("\nCould not process this request.")
            print("Check your API key, internet connection and package installation.")
            print(f"Technical detail: {error}")
            print("-" * 55)


if __name__ == "__main__":
    main()
