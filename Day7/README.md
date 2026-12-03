# SmartPharm AI – Day 7
## Multi-Agent Pharmacy Workflow with Human-in-the-Loop Approval

**Project:** SmartPharm AI  
**Tagline:** AI-Powered Pharmacy Operations & Patient Retention Management System  
**Module:** Day 7 – Agent Handoff, Shared State, Checkpointing and Human Approval

---

## 1. Project Overview

SmartPharm AI is an AI-powered pharmacy operations management system designed to help pharmacists and pharmacy owners manage routine pharmacy activities more efficiently.

Small and medium-sized pharmacies often face difficulties handling customer requests, medicine availability enquiries, prescription-related service requests, and manual record maintenance.

SmartPharm AI uses AI agents and workflow automation to assist with these operations while keeping the pharmacist involved in important decisions.

In Day 7, the project introduces a multi-agent workflow in which one agent understands the customer's request, another component handles pharmacist approval, and an operations component records approved requests.

The main objective is to demonstrate how AI agents can collaborate, share information, pause for human approval, and continue execution.

## 2. Problem Statement

Many pharmacies still depend on manual processes for handling customer enquiries and maintaining service records.

Common challenges include:

- Manually understanding and processing customer requests.
- Repeated enquiries about medicine availability.
- Time-consuming service-request recording.
- Lack of structured communication between customer support and pharmacy operations.
- Risk of processing sensitive requests without pharmacist verification.

SmartPharm AI aims to reduce repetitive administrative work through an AI-assisted workflow.

## 3. Objectives

The objectives of Day 7 are:

1. Build a multi-agent pharmacy workflow.
2. Separate customer support from pharmacy operations.
3. Transfer information between agents using shared state.
4. Collect structured information from customer requests.
5. Introduce human approval before saving a request.
6. Pause and resume workflow execution using LangGraph.
7. Maintain approved service requests in a CSV file.
8. Prevent rejected requests from being recorded.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | Access to an LLM |
| LangChain | Model and agent integration |
| LangGraph | Workflow orchestration |
| Pydantic | Structured data validation |
| CSV | Storing approved service requests |
| dotenv | Managing environment variables |
| VS Code | Development environment |

## 5. System Architecture

Day 7 introduces three major workflow responsibilities:

**1. Patient Support Agent**

- Receives the customer's message.
- Understands the customer's requirement.
- Extracts relevant information.
- Produces a structured pharmacy service request.
- Passes the request to the approval stage.

**2. Human Approval**

- Displays the extracted request for pharmacist review.
- Pauses the workflow until a decision is received.
- Continues if the request is approved.
- Stops the request-recording process if it is rejected.

**3. Pharmacy Operations**

- Receives the approved request.
- Saves the request into the pharmacy request CSV file.
- Returns a confirmation to the workflow.

### Architecture Diagram

```text
        Customer Message
               |
               v
    Patient Support Agent
               |
               v
     Extract Request Details
               |
               v
       Structured Output
          (Pydantic)
               |
               v
      Shared Workflow State
               |
               v
       Pharmacist Review
               |
         Human Decision
          /         \
         /           \
     APPROVE        REJECT
        |               |
        v               v
 Pharmacy Operations  Stop Recording
        |
        v
 Save Approved Request
        |
        v
 pharmacy_requests.csv
        |
        v
 Confirmation Response
```

## 6. Complete Workflow Explanation

### Step 1: Customer Request

The workflow starts when a customer submits a pharmacy-related service request.

Example:

> I want to enquire about the availability of a medicine.

The system receives the message and forwards it to the Patient Support Agent.

### Step 2: Patient Support Agent

The Patient Support Agent uses the language model to understand the customer's message.

It identifies the request type and extracts relevant information.

The extracted information is converted into a structured format using Pydantic.

### Step 3: Structured Request Extraction

Pydantic helps ensure that the request follows a predefined structure.

A pharmacy request may contain:

- Customer name
- Contact information
- Medicine name
- Request type
- Additional notes

Structured data makes it easier for the next workflow component to process the request.

### Step 4: Shared State and Agent Handoff

LangGraph maintains a shared state that carries information between workflow nodes.

Instead of passing information manually between unrelated components, each node reads or updates the shared workflow state.

The shared state can contain:

- Customer message
- AI-generated reply
- Extracted service request
- Approval status
- Request-recording result

This allows the workflow to maintain context throughout execution.

### Step 5: Human-in-the-Loop Approval

Before recording the request, the workflow pauses and asks for pharmacist approval.

LangGraph's `interrupt()` function is used to pause execution.

The pharmacist reviews the extracted details and chooses whether to approve or reject the request.

This ensures that the system does not independently process sensitive pharmacy-related requests.

### Step 6: Workflow Resume

After receiving the pharmacist's decision, the workflow resumes using:

`Command(resume=answer)`

The same conversation or workflow thread ID is used to continue the paused execution.

If approved, the workflow moves to Pharmacy Operations.

If rejected, the request is not saved.

### Step 7: Pharmacy Operations

The Pharmacy Operations component receives the approved request.

It records the request in:

`data/pharmacy_requests.csv`

This creates a simple record of approved customer service requests.

### Step 8: Final Response

After processing, the system returns an appropriate response indicating whether the request was approved and recorded or rejected.

## 7. Human-in-the-Loop Implementation

Human-in-the-loop is one of the most important concepts introduced in Day 7.

It means that an AI workflow can pause and request human intervention before continuing with an important action.

The workflow uses two important LangGraph concepts:

**`interrupt()`**

- Pauses workflow execution.
- Requests a human decision.
- Preserves the workflow checkpoint for continuation.

**`Command(resume=answer)`**

- Supplies the human's decision.
- Resumes the paused workflow.
- Allows the next workflow step to execute.

A `thread_id` identifies the workflow execution so that the correct paused workflow can be resumed.

### Approval Logic

| Human Decision | Workflow Result |
|---|---|
| Approve | Request is passed to Pharmacy Operations |
| Reject | Request is not recorded |
| No decision | Workflow remains paused |

## 8. Project Folder Structure

```text
Day7/
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── data/
│   └── pharmacy_requests.csv
│
└── tests/
    └── test_cases.csv
```

### File Descriptions

| File | Responsibility |
|---|---|
| `app.py` | Application entry point and user interaction |
| `graph.py` | LangGraph workflow, shared state and approval process |
| `tools.py` | Pharmacy operations and request-recording functions |
| `requirements.txt` | Python dependencies |
| `.env.example` | Example environment configuration |
| `.gitignore` | Prevents sensitive and unnecessary files from being committed |
| `data/` | Stores approved pharmacy request records |
| `tests/` | Contains test cases |

## 9. Installation and Execution

### Prerequisites

- Python installed on the system.
- VS Code or another Python editor.
- Groq API key.
- Internet connection for API access.

### Step 1: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 2: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project directory.

Add your private API key:

```env
GROQ_API_KEY=your_actual_api_key
```

Never upload the actual `.env` file to GitHub.

### Step 5: Run the Application

```bash
python app.py
```

Follow the application prompts to submit a request and test the approval workflow.

## 10. Test Scenarios

| Test Case | Input / Action | Expected Result |
|---|---|---|
| TC01 | Submit a valid pharmacy service request | Agent extracts request details |
| TC02 | Submit an unclear request | Agent attempts to clarify or identify missing information |
| TC03 | Approve a request | Request is recorded |
| TC04 | Reject a request | Request is not recorded |
| TC05 | Resume a paused workflow | Workflow continues using its checkpoint |
| TC06 | Submit another request | A separate workflow execution is handled |
| TC07 | Check the CSV file | Only approved requests are recorded |

## 11. Key Concepts Learned

The major concepts implemented in Day 7 include:

**Agent Handoff:** Transferring information and responsibility between different agents or workflow components.

**Shared State:** A common data structure that stores information throughout the workflow.

**Structured Output:** Converting unstructured customer messages into validated data using Pydantic.

**Checkpointing:** Saving workflow execution progress so that it can be continued later.

**Human-in-the-Loop:** Pausing AI execution to obtain human approval.

**Interrupt and Resume:** Using LangGraph's `interrupt()` and `Command(resume=...)` to control workflow execution.

**Separation of Responsibilities:** Keeping customer support, approval and operations logic separate.

## 12. Security and Safety Considerations

Since SmartPharm AI is designed for pharmacy operations, safety is essential.

- Prescription information must be verified by a qualified pharmacist.
- AI-extracted medicine names and dosage details must not be treated as confirmed medical instructions.
- The system must not independently prescribe medicines or change dosages.
- Medicine substitutions require pharmacist review and appropriate professional authorization.
- Customer information should be protected.
- Only necessary information should be collected and stored.
- API keys and credentials must never be committed to GitHub.
- Human approval in this prototype authorizes recording a service request for staff review; it does not authorize dispensing or treatment decisions.

## 13. Current Limitations

This Day 7 implementation is a learning prototype.

- The workflow uses a CSV file for basic record storage.
- In-memory checkpointing is temporary and does not provide reliable persistence across application restarts.
- The system is not connected to a real pharmacy inventory database.
- It does not independently verify prescriptions.
- It does not provide clinical diagnosis or treatment recommendations.
- Production deployment would require secure authentication, database storage, privacy controls and persistent workflow checkpointing.

## 14. Future Enhancements

Possible future improvements include:

1. Integrating a real pharmacy inventory database.
2. Adding medicine expiry and low-stock alerts.
3. Introducing prescription image extraction with pharmacist verification.
4. Adding customer refill reminders with consent.
5. Integrating secure notification services.
6. Using persistent workflow checkpointing.
7. Introducing role-based access for pharmacists and owners.
8. Connecting the system to a secure pharmacy management platform.

## 15. Conclusion

Day 7 transformed SmartPharm AI from a basic AI interaction into a controlled multi-step agent workflow.

The implementation demonstrates how an AI agent can understand a customer request, generate structured information, transfer it through shared state, pause for human approval and continue execution after receiving a decision.

The most important achievement is the introduction of human-in-the-loop approval, which ensures that important pharmacy-related service requests are reviewed before being recorded.

**SmartPharm AI – Making Pharmacy Operations Smarter, Safer and More Efficient.**
