
# SmartPharm AI – Day 8
## Supervisor Agent and Multi-Agent Team Architecture

**Project:** SmartPharm AI  
**Tagline:** AI-Powered Pharmacy Operations & Patient Retention Management System  
**Module:** Day 8 – Supervisor Agent, Specialized Agents, Tool Integration and Multi-Agent Coordination

---

## 1. Project Overview

SmartPharm AI is an AI-powered pharmacy operations management system designed to help pharmacists and pharmacy owners automate routine administrative activities.

Pharmacies regularly handle different types of customer enquiries, such as medicine availability, pharmacy timings, general service questions and customer requests.

Handling all these activities manually can consume time and create unnecessary workload.

In Day 8, SmartPharm AI introduces a multi-agent team architecture. Instead of depending on a single AI agent for every task, the system uses multiple specialized agents, each responsible for a particular pharmacy operation.

A Supervisor Agent receives the user's message, identifies the appropriate task and routes it to the relevant specialist agent.

The specialist agent performs the assigned task using the available tools and returns the result.

## 2. Problem Statement

A pharmacy handles several activities every day:

- Answering medicine availability enquiries.
- Responding to pharmacy-related questions.
- Providing pharmacy timing information.
- Handling customer service requests.
- Recording approved requests.
- Managing different types of customer interactions.

When all these activities are handled manually or by a single general-purpose assistant, the process can become inefficient.

SmartPharm AI addresses this problem through specialized AI agents that work together under a central Supervisor Agent.

## 3. Objectives

The main objectives of Day 8 are:

1. Create a Supervisor Agent to coordinate the workflow.
2. Develop specialized agents for different pharmacy tasks.
3. Route customer messages to the correct agent.
4. Integrate tools with specialized agents.
5. Maintain shared state between agents.
6. Support multi-agent communication and handoff.
7. Prevent unnecessary agent execution loops.
8. Maintain logs for monitoring workflow execution.
9. Integrate the human approval process for requests that require it.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | Access to the language model |
| LangChain | Agent and tool integration |
| LangGraph | Multi-agent workflow orchestration |
| Pydantic | Structured output and validation |
| CSV | Basic request and data storage |
| Logging | Tracking workflow activities |
| dotenv | Environment variable management |
| VS Code | Development environment |

## 5. Multi-Agent System Architecture

Day 8 introduces a team of agents with different responsibilities.

### 5.1 Supervisor Agent

The Supervisor Agent is the central coordinator.

Responsibilities:

- Receives the customer's message.
- Understands the user's intention.
- Selects the appropriate specialist agent.
- Transfers control to the selected agent.
- Checks whether the task is completed.
- Routes the workflow to another agent when necessary.
- Ends the workflow when the response is ready.

The Supervisor does not need to perform every task itself. Its main responsibility is coordination.

### 5.2 Patient Support Agent

This agent handles customer-related enquiries and service requests.

Responsibilities:

- Understands customer messages.
- Answers general pharmacy service enquiries.
- Extracts customer request details.
- Uses the pharmacy FAQ tool when needed.
- Prepares structured service requests.
- Passes requests requiring approval to the appropriate human-review stage.

### 5.3 Inventory and Expiry Agent

This agent handles medicine availability and basic inventory-related enquiries.

Responsibilities:

- Checks medicine availability using inventory data.
- Retrieves available stock information.
- Identifies low-stock situations when supported by the data.
- Provides relevant inventory information.
- Reports missing or unavailable medicine information.

The agent must not independently approve medicine substitutions or dispensing decisions.

### 5.4 Pharmacy Operations Agent

This agent handles pharmacy administrative operations.

Responsibilities:

- Receives approved service requests.
- Records approved requests.
- Uses the appropriate storage tool.
- Returns the operation result to the workflow.

### 5.5 Human Approval Component

The pharmacist or authorized staff member reviews requests that require approval.

Responsibilities:

- Reviews extracted request details.
- Approves or rejects the request.
- Ensures that sensitive operations are not completed without human review.

Human approval remains separate from AI-generated decisions.

## 6. System Architecture Diagram

```text
                Customer Message
                       |
                       v
                Supervisor Agent
                       |
             Intent Identification
                       |
          +------------+------------+
          |            |            |
          v            v            v
    Patient Support  Inventory   Pharmacy FAQ
       Agent          Agent        Tool
          |            |
          v            v
     Customer      Stock Details
      Request           |
          |             |
          v             |
    Human Approval      |
          |             |
       +--+--+           |
       |     |           |
    Approve Reject       |
       |     |           |
       v     v           |
 Pharmacy  Stop          |
 Operations               |
       |                  |
       +--------+---------+
                |
                v
          Supervisor Agent
                |
                v
          Final Response
```

The exact routing depends on the user's message and the workflow implementation.

## 7. Complete Workflow Explanation

### Step 1: Customer Sends a Message

The workflow begins when a customer submits a message.

Examples:

- "Is paracetamol available?"
- "What are your pharmacy timings?"
- "I want to enquire about a medicine."
- "How can I contact the pharmacy?"

The message is passed to the Supervisor Agent.

### Step 2: Supervisor Identifies the Intent

The Supervisor analyzes the message and decides which specialist agent should handle the task.

For example:

| Customer Message | Appropriate Handler |
|---|---|
| Medicine availability enquiry | Inventory Agent |
| General customer enquiry | Patient Support Agent |
| Pharmacy timings | Pharmacy Hours Tool |
| General pharmacy FAQ | Patient Support Agent with FAQ Tool |
| Approved request recording | Pharmacy Operations Agent |

### Step 3: Agent Routing

The Supervisor routes the task to the appropriate specialist.

This avoids sending every request through the same agent.

The routing decision is represented using structured output, such as a Pydantic model with a predefined set of valid agent names.

### Step 4: Specialist Agent Executes the Task

The selected agent receives the message and performs its assigned responsibility.

It can use tools to retrieve information or complete permitted operations.

Examples:

- Inventory Agent checks medicine stock.
- Patient Support Agent searches pharmacy FAQs.
- Pharmacy Operations Agent records an approved request.

### Step 5: Tool Execution

Tools allow agents to interact with external data or application functions.

The Day 8 pharmacy implementation maps the original bakery workflow tools to pharmacy-related tools.

| Bakery Example | SmartPharm AI Equivalent |
|---|---|
| MENU | INVENTORY |
| HOURS | PHARMACY_HOURS |
| FAQS | PHARMACY_FAQS |
| `sweet_crumbs_faq()` | `smartpharm_faq()` |
| `get_price()` | `get_medicine_stock()` |
| `is_open()` | `get_pharmacy_hours()` |
| `search_faq()` | `search_pharmacy_faq()` |
| `save_order()` | `save_approved_request()` |
| `data/orders.csv` | `data/pharmacy_requests.csv` |

### Step 6: Shared State Updates

All agents communicate through a shared workflow state.

The state stores important information required by different agents.

Typical state fields include:

- `message` – Original customer message.
- `reply` – Response generated by the agent.
- `service_request` – Extracted customer request.
- `inventory_report` – Medicine availability information.
- `approved` – Human approval status.
- `request_record` – Request-recording result.
- `done` – Indicates whether processing is complete.
- `next` – Indicates the next workflow destination.

This shared state helps agents exchange information without losing the context of the original request.

### Step 7: Human Approval

If a service request requires approval, the workflow sends it for pharmacist review.

The pharmacist can approve or reject the request.

- Approved requests can move to Pharmacy Operations.
- Rejected requests must not be recorded as approved requests.

### Step 8: Final Response

After the specialist agent completes its work, the result is returned to the Supervisor.

The Supervisor determines whether the task is complete or another agent must be called.

Finally, the system returns a response to the customer.

## 8. Important Tools and Functions

The following functions represent the main concepts used in the Day 8 pharmacy adaptation. Exact implementations depend on the project files.

| Function / Concept | Purpose |
|---|---|
| `create_agent()` | Creates an AI agent with a model, tools and instructions |
| `get_medicine_stock()` | Retrieves medicine stock information |
| `get_pharmacy_hours()` | Retrieves pharmacy operating hours |
| `search_pharmacy_faq()` | Searches pharmacy FAQ information |
| `save_approved_request()` | Records an approved service request |
| `invoke()` | Executes an agent or workflow |
| `StateGraph` | Creates a graph-based workflow |
| Conditional routing | Selects the next agent based on a decision |
| `GraphRecursionError` | Handles excessive graph execution loops |
| Logging | Records workflow events and errors |

## 9. Conditional Routing and Supervisor Decisions

The Supervisor uses routing decisions to determine which agent should execute next.

A structured decision can contain:

- The selected agent.
- The reason for selecting that agent.
- Whether the task is finished.

Using a restricted set of possible agent names helps prevent invalid routing decisions.

The workflow may follow this pattern:

```text
Customer Message
       |
       v
Supervisor Decision
       |
       v
Select Specialist Agent
       |
       v
Execute Agent
       |
       v
Check Completion
       |
    +--+--+
    |     |
 Continue Finish
    |     |
    v     v
Another  Final
Agent   Response
```

## 10. Loop Protection and Error Handling

Multi-agent workflows can sometimes repeatedly transfer control between agents.

For example, if the Supervisor keeps sending a task to another agent without recognizing that it is complete, the workflow may continue unnecessarily.

To prevent this, Day 8 introduces:

**Recursion Limit**

- Restricts the maximum number of graph execution steps.
- Prevents endless agent routing.
- Helps control workflow execution.

**GraphRecursionError**

- Used to identify when graph execution exceeds the configured recursion limit.
- Allows the application to handle the failure instead of terminating unexpectedly.

**Logging**

- Records important workflow activities.
- Helps identify which agent was executed.
- Supports debugging and monitoring.

The recursion limit is a safeguard, not a substitute for correct routing logic.

## 11. Project Folder Structure

The Day 8 implementation is organized around the following files:

```text
Day8/
│
├── app.py
├── agents.py
├── team.py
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
| `agents.py` | Creates and configures specialized agents |
| `team.py` | Coordinates the Supervisor and specialist agents |
| `tools.py` | Contains pharmacy tools and operations |
| `requirements.txt` | Project dependencies |
| `.env.example` | Example environment configuration |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `data/` | Stores pharmacy-related records |
| `tests/` | Contains test scenarios |

## 12. Installation and Execution

### Prerequisites

- Python installed.
- VS Code or another Python editor.
- Groq API key.
- Internet connection.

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

### Step 4: Configure the API Key

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_actual_api_key
```

Never upload the actual `.env` file or private credentials to GitHub.

### Step 5: Run the Application

```bash
python app.py
```

Submit different pharmacy-related enquiries to test the Supervisor and specialist agents.

## 13. Test Scenarios

| Test Case | Input / Action | Expected Result |
|---|---|---|
| TC01 | Ask about medicine availability | Inventory Agent handles the enquiry |
| TC02 | Ask about pharmacy timings | Pharmacy Hours Tool returns the information |
| TC03 | Ask a general pharmacy question | Patient Support Agent handles the enquiry |
| TC04 | Ask a question covered by the FAQ | FAQ tool retrieves relevant information |
| TC05 | Submit a service request | Request is prepared for human review |
| TC06 | Approve a request | Pharmacy Operations records it |
| TC07 | Reject a request | Request is not recorded as approved |
| TC08 | Trigger repeated routing | Recursion protection prevents unlimited execution |
| TC09 | Check workflow logs | Relevant execution events are recorded |

## 14. Key Concepts Learned

**Multi-Agent System:** A system in which multiple specialized agents collaborate to complete different tasks.

**Supervisor Agent:** The central agent responsible for assigning work and coordinating other agents.

**Specialized Agents:** Agents designed to handle particular responsibilities.

**Tool Calling:** Allowing an agent to use Python functions or other connected tools to perform tasks.

**Shared State:** A common data structure used to exchange information between agents.

**Conditional Routing:** Selecting the next workflow step based on a decision.

**Recursion Limit:** Restricting excessive workflow execution.

**Logging:** Recording workflow events to support debugging and monitoring.

**Agent Coordination:** Allowing different agents to work together as a team.

## 15. Security and Safety Considerations

- Use fictional data for demonstrations.
- Never expose private API keys or credentials.
- Inventory information must come from the available pharmacy data.
- AI-generated availability information must not be treated as real-time unless connected to an updated inventory source.
- Human approval is required for sensitive pharmacy operations.
- AI agents must not independently diagnose, prescribe or change dosages.
- Medicine substitutions require qualified pharmacist review and applicable authorization.
- Customer information must be protected and collected only when necessary.
- Notifications involving customer information require consent and appropriate security protections.




## 16. Conclusion

Day 8 expanded SmartPharm AI from a basic agent workflow into a coordinated multi-agent system.

The Supervisor Agent identifies customer intent and assigns tasks to specialized agents. These agents use pharmacy-related tools, share workflow information and return their results to the central coordinator.

The implementation demonstrates how multiple AI agents can collaborate to automate different pharmacy operations while retaining human oversight for sensitive actions.

**SmartPharm AI – Making Pharmacy Operations Smarter, Safer and More Efficient.**
