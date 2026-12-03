# 💊 SmartPharm AI
### AI-Powered Pharmacy Management System

## 1. Project Overview

SmartPharm AI is a pharmacy management application designed to reduce manual work in pharmacies by automating prescription text extraction, customer management, inventory tracking, expiry monitoring, refill estimation and business analytics.

## 2. Problem We Solve

Pharmacies face difficulties with:
- Reading and recording prescriptions.
- Managing medicine stock and expiry dates.
- Maintaining customer and purchase records.
- Tracking possible medicine refills.
- Monitoring daily sales and business performance.

**Our solution:** A centralized application that helps pharmacists manage these activities efficiently.

## 3. Main Modules

| Module | Main Function |
|---|---|
| Dashboard | Overall pharmacy status |
| Prescription Desk | Upload prescriptions and extract text using OCR |
| Customer Management | Manage customer records |
| Inventory Management | Track medicine quantities and stock |
| Expiry Management | Identify near-expiry medicines |
| Refill Management | Estimate possible refill dates |
| Sales Management | Monitor sales and revenue |
| Safety Review | Pharmacist verification |
| Business Analytics | View pharmacy performance |
| Notification Center | Display important alerts |
| Operations Assistant | Assist with common pharmacy queries |


### How the system works


**1. Input:** Pharmacist uploads prescriptions and enters customer, medicine and sales information.

**2. Processing:** OCR extracts prescription text. Application logic processes inventory, expiry, refill and sales information.

**3. Storage:** Records are maintained in the SQLite database.

**4. Monitoring:** The application identifies low-stock items, near-expiry medicines and possible refill dates.

**5. Output:** Dashboards, reports and notifications help pharmacy staff take action.

**6. Human review:** Pharmacists verify prescriptions and handle sensitive decisions.


## 5. Day-wise Workshop Tasks

| Day | Task Completed |
|---|---|
| **Day 1** | Connected Groq API and created the first LLM application using system prompts. |
| **Day 2** | Learned prompt engineering, few-shot prompting, JSON, Python functions, decorators and memory. |
| **Day 3** | Implemented LangChain models, prompt templates, chains and basic agents. |
| **Day 4** | Implemented tools, tool calling, Pydantic structured output and CSV logging. |
| **Day 5** | Learned embeddings, text chunking, ChromaDB, semantic search and RAG. |
| **Day 6** | Created LangGraph workflows using states, nodes, edges and conditional routing. |
| **Day 7** | Implemented multiple agents, shared state and human-in-the-loop approval with pause and resume. |
| **Day 8** | Built a supervisor-based multi-agent workflow with specialist agents, routing and logging. |
| **Day 9** | Developed Telegram bot integration, approval buttons, Google Sheets and Gmail integration concepts. |

## 6. Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Tesseract OCR
- Pytesseract
- Pillow
- LangChain
- LangGraph
- Groq API
- ChromaDB
- Pydantic
- Telegram Bot API

*The LangChain, LangGraph and Telegram components belong to the separate workshop agent prototype; they are not all integrated into the current Streamlit web application.*

## 7. Main Application Files

| File | Purpose |
|---|---|
| `app.py` | Main application interface |
| `database.py` | Database creation and management |
| `services.py` | Application operations |
| `ocr_service.py` | Prescription OCR processing |
| `agents.py` | Operations assistant logic |
| `requirements.txt` | Required Python packages |

## 8. Run the Application

```powershell
python -m pip install -r requirements.txt
```

```powershell
python -m streamlit run app.py
```

Open: `http://localhost:8501`

## 9. Project Outcome

SmartPharm AI brings important pharmacy operations into one application. It helps organize prescriptions, customers, inventory, expiry information, refill estimates and business records.

**SmartPharm AI – Smarter Pharmacy Operations Through Automation.**

*Note: OCR results and refill dates require verification. The application supports pharmacists and does not replace professional medical judgement.*
