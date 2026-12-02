
PHARMACY_HOURS = {
    "monday": "9:00 AM to 8:00 PM",
    "tuesday": "9:00 AM to 8:00 PM",
    "wednesday": "9:00 AM to 8:00 PM",
    "thursday": "9:00 AM to 8:00 PM",
    "friday": "9:00 AM to 8:00 PM",
    "saturday": "9:00 AM to 8:00 PM",
    "sunday": "10:00 AM to 2:00 PM",
}

# These are fictional store policies for the demo, not medical guidance.
PHARMACY_FAQS = {
    "hours": "Demo pharmacy hours are Monday to Saturday 9 AM to 8 PM and Sunday 10 AM to 2 PM.",
    "prescription": "Prescription medicines require a valid prescription and pharmacist verification before dispensing.",
    "refill": "A refill request is recorded for pharmacist review. A request does not guarantee approval or dispensing.",
    "availability": "Medicine availability must be checked against the pharmacy's current inventory by staff.",
    "payment": "The demo pharmacy accepts cash and UPI. This is a fictional demonstration policy.",
    "delivery": "Delivery availability is confirmed by pharmacy staff after checking the service area and order details.",
    "returns": "Returns and exchanges are handled by pharmacy staff according to applicable law and store policy.",
    "privacy": "Customer information should be collected only when needed, protected, and used with the customer's consent.",
    "reminders": "Refill reminders are estimates only and are sent only when the customer has provided consent.",
    "interaction": "Medicine interaction questions must be checked by a qualified pharmacist using a reliable clinical reference.",
    "alternatives": "Any possible medicine alternative is for pharmacist review only. The system never substitutes a medicine automatically.",
    "expiry": "Staff review medicines nearing expiry and follow the pharmacy's approved return or disposal process.",
}

# Persistent ChromaDB collection, following the Day 8 workshop pattern.
CHROMA_DIR = DATA_DIR / "chroma"
chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
faq_collection = chroma_client.get_or_create_collection(name="smartpharm_faq")
faq_collection.upsert(
    ids=list(PHARMACY_FAQS.keys()),
    documents=list(PHARMACY_FAQS.values()),
    metadatas=[{"topic": key} for key in PHARMACY_FAQS.keys()],
)


def _normalise(value: str) -> str:
    return re.sub(r"\s+", " ", value.lower().strip())


@tool
def get_medicine_stock(medicine_name: str) -> str:
    """Look up the fictional demo stock for a medicine by its name and strength."""
    query = _normalise(medicine_name)
    for name, item in INVENTORY.items():
        if query == name or query in name or name in query:
            return (
                f"Demo inventory for {name}: quantity={item['quantity']}, "
                f"reorder_level={item['reorder_level']}, expiry={item['expiry_date']}, "
                f"batch={item['batch']}. Verify physical stock with pharmacy staff."
            )
    return "No exact match in the fictional demo inventory. Ask staff to verify the medicine name and strength."


@tool
def get_low_stock_medicines() -> str:
    """List fictional demo medicines whose quantity is at or below reorder level."""
    rows = [
        f"{name}: quantity {item['quantity']}, reorder level {item['reorder_level']}"
        for name, item in INVENTORY.items()
        if int(item["quantity"]) <= int(item["reorder_level"])
    ]
    return "Low-stock demo items:\n" + ("\n".join(rows) if rows else "None found.")


@tool
def get_near_expiry_medicines(days_ahead: int = 30) -> str:
    """List fictional demo medicines expiring within the next number of days (maximum 365)."""
    days = max(0, min(int(days_ahead), 365))
    today = date.today()
    cutoff = today + timedelta(days=days)
    rows: list[str] = []
    for name, item in INVENTORY.items():
        expiry = date.fromisoformat(str(item["expiry_date"]))
        if today <= expiry <= cutoff:
            rows.append(
                f"{name}: expiry {expiry.isoformat()}, quantity {item['quantity']}, "
                f"batch {item['batch']}"
            )
    return f"Demo medicines expiring within {days} days:\n" + ("\n".join(rows) if rows else "None found.")


@tool
def search_pharmacy_faq(question: str) -> str:
    """Search pharmacy store policies and FAQs; do not use this for diagnosis or treatment advice."""
    result = faq_collection.query(query_texts=[question], n_results=3)
    documents = (result.get("documents") or [[]])[0]
    return "\n".join(documents) if documents else "No matching pharmacy policy was found. Please ask pharmacy staff."


def save_approved_request(request: dict[str, Any]) -> str:
    """Append one pharmacist-approved service request to a CSV audit file."""
    path = DATA_DIR / "pharmacy_requests.csv"
    fields = [
        "request_id", "customer_name", "request_type", "medicine_name",
        "customer_note", "status", "created_at",
    ]
    row = {field: request.get(field, "") for field in fields}
    row["status"] = "approved_for_staff_review"
    row["created_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
    is_new = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow(row)
    return str(path)


def get_pharmacy_hours(day: str) -> str:
    """Return demo opening hours for a weekday."""
    hours = PHARMACY_HOURS.get(_normalise(day))
    return f"Demo pharmacy hours on {day.title()}: {hours}." if hours else "Please provide a weekday name."
