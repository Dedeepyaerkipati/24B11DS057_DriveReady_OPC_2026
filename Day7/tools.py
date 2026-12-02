import csv
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY is missing. Create a .env file beside app.py "
        "and add GROQ_API_KEY=your_private_key."
    )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0,
    max_retries=3,
)

DATA_DIR = Path("data")
REQUESTS_FILE = DATA_DIR / "pharmacy_requests.csv"


def save_approved_request(request: dict) -> None:
    """Save a request only after the pharmacist has approved it."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    fields = [
        "request_id",
        "customer_name",
        "request_type",
        "medicine_name",
        "quantity",
        "customer_note",
        "status",
    ]

    file_exists = REQUESTS_FILE.exists()
    with REQUESTS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if not file_exists:
            writer.writeheader()

        row = {field: request.get(field, "") for field in fields}
        row["status"] = "PHARMACIST_APPROVED_PENDING_PHARMACY_ACTION"
        writer.writerow(row)
