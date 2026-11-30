# Day 5 – CampusConnect: AI-Powered College Helpdesk Assistant

## 1. Project Overview

CampusConnect is an AI-powered college helpdesk assistant designed to help students get information about college-related activities and services.

Students can ask questions about examinations, attendance, fees, library facilities, placements, scholarships, events, hostel facilities and transportation.

The assistant uses Retrieval-Augmented Generation (RAG), embeddings and a vector database to retrieve relevant information and generate helpful responses.

## 2. Objectives

- Build an AI-powered college helpdesk assistant.
- Create a college knowledge base.
- Implement text chunking and embeddings.
- Store and retrieve information using ChromaDB.
- Implement RAG-based question answering.
- Create tools for department routing and query classification.
- Register student support tickets.
- Maintain conversation memory using thread IDs.

## 3. Features Implemented

### 3.1 College Knowledge Base
Created a knowledge base containing information about 10 college-related categories, including examinations, attendance, fees, library, placements, scholarships, events, ID cards, hostel and transport.

### 3.2 Text Chunking
Divided the college information into smaller text chunks to improve information retrieval.

### 3.3 Embeddings
Used the `all-MiniLM-L6-v2` sentence-transformer model to convert text into numerical vector representations.

### 3.4 ChromaDB Vector Database
Stored the generated document embeddings and text chunks in ChromaDB for semantic search.

### 3.5 Semantic Search
Implemented semantic search to retrieve relevant information based on the meaning of a student's question.

### 3.6 Retrieval-Augmented Generation (RAG)
Integrated information retrieval with the Groq language model so the assistant can generate responses using retrieved college information.

### 3.7 Department Routing
Implemented a Python function to identify the appropriate college office based on a student's query.

### 3.8 Query Classification
Classifies student messages into three categories:

- Question
- Complaint
- Request

### 3.9 Structured Support Tickets
Used Pydantic to validate student support ticket details such as student name, department, category, issue and priority.

### 3.10 CSV Ticket Storage
Implemented ticket registration and storage using a CSV file named `campusconnect_tickets.csv`.

### 3.11 AI Agent and Tool Calling
Integrated Groq function calling so the AI assistant can select and execute available tools when required.

### 3.12 Conversation Memory
Implemented conversation history using thread IDs to maintain separate conversations for different students.

## 4. Technologies Used

- Python
- Google Colab
- Groq API
- Groq GPT-OSS-20B model
- ChromaDB
- Sentence Transformers
- all-MiniLM-L6-v2
- Pydantic
- Pandas
- CSV

## 5. Project Structure

```text
Day-5/
│
├── task.py
├── README.md
├── day5_tests.csv
└── campusconnect_tickets.csv
```

Note: The CSV files are generated when the program runs. They can be downloaded from Google Colab and uploaded to GitHub.

## 6. How to Run the Project

1. Open the Day-5 notebook in Google Colab.
2. Restart the runtime if an earlier package compatibility issue occurred.
3. Add the Groq API key as `GROQ_API_KEY` in Google Colab Secrets.
4. Run the complete implementation cell.
5. Wait for package installation, embedding model download and database creation.
6. Run the interactive chat using:

```python
start_chat()
```

7. Enter college-related questions and check the assistant's responses.

## 7. Sample Test Questions

| No. | Test Question | Expected Result |
|---|---|---|
| 1 | Where can I get my examination hall ticket? | Examination Cell information |
| 2 | Who handles attendance problems? | Class Coordinator information |
| 3 | Where can I ask about fee receipts? | Accounts Section information |
| 4 | Who handles scholarship applications? | Scholarship Section information |
| 5 | Where can I get placement information? | Placement Cell information |

## 8. Generated Files

**campusconnect_tickets.csv**

Stores registered student support tickets with details such as student name, department, category, issue and priority.

**day5_tests.csv**

Stores the test questions, retrieved information and test status.

## 9. Important Notes

- The college information used in this project is sample information and should be replaced with verified official college details.
- The assistant should not invent examination dates, fee amounts, deadlines or official policies.
- The Groq API key is stored securely in Google Colab Secrets and should never be uploaded to GitHub.
- ChromaDB and conversation memory use in-memory storage in this implementation. Their data is reset when the runtime restarts.
- The project uses direct Groq function calling rather than LangChain agent execution.

