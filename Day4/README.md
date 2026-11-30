# Day 4 – CampusConnect: Tools, Structured Output and Ticket Management

## Project Overview

CampusConnect is an AI-powered college helpdesk assistant developed using Python, LangChain and Groq API.

It helps students get guidance about college-related queries such as examinations, attendance, fees, library, placements, scholarships and other college services.

In Day 4, I extended the CampusConnect project by adding Python tools, structured output using Pydantic and student support ticket management using a CSV file.

## Features

- **Department Routing:** Identifies the appropriate college office based on the student's query.
- **Query Classification:** Classifies student messages into question, complaint or request.
- **AI Agent:** Uses a LangChain agent to understand student queries and select suitable tools.
- **Ticket Registration:** Allows students to register support tickets.
- **Structured Output:** Uses Pydantic to organize student information into a structured support ticket.
- **CSV Storage:** Saves student support tickets in a CSV file.
- **Ticket Display:** Displays the saved student ticket records.
- **Agent Tool Inspection:** Displays agent messages and tool interactions for testing.

## Technologies Used

- Python
- Google Colab
- LangChain
- LangChain-Groq
- Groq API
- Pydantic
- Pandas
- CSV

## Project Structure

```text
Day-4/
│
├── task.py
└── README.md
```

The `task.py` file contains the Python implementation of the CampusConnect agent, tools, structured output and ticket management.

The `README.md` file contains the project description and instructions.

The `campusconnect_tickets.csv` file is generated when student tickets are registered.

## Installation and Setup

### 1. Install Required Libraries

```python
!pip install -q langchain langchain-groq pydantic pandas
```

### 2. Configure Groq API Key

Create a secret named `GROQ_API_KEY` in Google Colab Secrets and enable notebook access.

The API key is accessed using:

```python
from google.colab import userdata

import os

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

### 3. Connect Groq Model

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)
```

### 4. Run the Code

Run the notebook cells in the correct order:

1. Install the required libraries.
2. Configure the Groq API connection.
3. Define the Pydantic ticket model.
4. Create the department routing and query classification tools.
5. Create the ticket registration tool.
6. Define the system prompt.
7. Create the CampusConnect agent.
8. Run the testing code.

## Example Interaction

**Student:** Hi, I am Ravi from Data Science. My attendance record is incorrect. Which department should I contact?

**CampusConnect:** Please contact the Class Coordinator for assistance with your attendance issue.

**Student:** Please register a complaint ticket.

**CampusConnect:** The assistant collects the required information and uses the ticket registration tool to save the complaint.

## Ticket Management

Student support tickets are stored in a CSV file named:

`campusconnect_tickets.csv`

The file contains the following fields:

- Student Name
- Department
- Category
- Issue
- Priority
- Status

The ticket status is initially stored as Open.

## Testing

The application is tested using different student queries.

The tests cover:

- Department routing.
- Question, complaint and request classification.
- Student query handling using the AI agent.
- Student support ticket registration.
- Pydantic structured output.
- Displaying saved ticket records.
- Inspecting agent tool calls.

## Important Configuration

- The Groq API key must be configured before running the application.
- Run notebook cells in the correct order.
- The department names and office details are sample mappings and should be updated with verified college information.
- The assistant should not invent official college policies, examination dates, fee details or contact numbers.
- Students should never be asked for passwords, OTPs or bank details.

## Security and Notes

- The Groq API key should be kept private.
- API keys should not be uploaded to GitHub.
- Student tickets are stored locally in a CSV file.
- Download the CSV file from Google Colab before the runtime is reset because runtime files may be deleted.

## Conclusion

In Day 4, I extended CampusConnect by integrating tools with a LangChain agent. I also implemented structured ticket generation using Pydantic and saved student support requests into a CSV file.

This helped me understand how AI agents use Python tools to perform tasks and manage structured information.
