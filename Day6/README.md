# Day 6 – Workflows, Planning and LangGraph

This project is part of the Day 6 AI Agents Workshop. It demonstrates workflows, planning approaches, and multi-agent systems using LangGraph.

The project uses a **Sweet Crumbs Home Bakery Chatbot** as a practical example. It helps customers ask questions about the bakery and place cake orders using specialized AI agents and tools.

## Learning Objectives

- Understand the difference between workflows and AI agents.
- Learn planning approaches such as Chain-of-Thought (CoT), ReAct, and Plan-and-Execute.
- Understand LangGraph architecture.
- Learn about state, nodes, edges, and conditional edges.
- Build an intent classifier to identify customer requests.
- Create specialized FAQ and Order agents.
- Connect tools with AI agents.
- Execute and visualize a LangGraph workflow.

## 1. Workflows vs Agents

**Workflows:** A workflow follows a predefined sequence of steps controlled by code.

**AI Agents:** Agents use an AI model to decide what actions to perform and which tools to use to complete a task.

## 2. Planning Approaches

### Chain-of-Thought (CoT)
The model breaks a problem into smaller reasoning steps before providing an answer.

### ReAct
ReAct combines reasoning and action. The agent decides which tool to use, observes the result, and continues until it completes the task.

### Plan-and-Execute
The agent first creates a plan and then executes the planned steps one by one.

## 3. LangGraph

LangGraph is a framework used to build stateful AI applications and multi-agent workflows.

Important components:

- **State:** Stores information shared between nodes.
- **Node:** Performs a particular task in the workflow.
- **Edge:** Connects one node to another.
- **Conditional Edge:** Selects the next node based on a condition.
- **START:** Entry point of the graph.
- **END:** Indicates the completion of the workflow.

## 4. Project: Sweet Crumbs Home Bakery Chatbot

The chatbot handles customer questions and cake orders.

It classifies each customer message into three categories:

- **FAQ:** Questions about bakery prices, opening hours, delivery, payment, and policies.
- **Order:** Requests to place a cake order.
- **Other:** Greetings or messages that do not belong to the FAQ or order categories.

## 5. Project Workflow

The chatbot follows this process:

1. Receives a customer message.
2. Classifies the message using an AI model.
3. Identifies the customer's intent.
4. Routes the request to the appropriate agent.
5. The selected agent uses tools when required.
6. Returns a response to the customer.

### Workflow Diagram

```mermaid
flowchart TD
    A([START]) --> B[Classify Customer Message]
    B -->|FAQ| C[FAQ Agent]
    B -->|Order| D[Order Agent]
    B -->|Other| E[General Response]
    C --> F([END])
    D --> F
    E --> F
```

## 6. Tools Used

| Tool | Description |
|---|---|
| `search_faq` | Searches for answers to bakery-related questions. |
| `get_price` | Retrieves the price of bakery items and calculates the total. |
| `is_open` | Provides bakery opening hours. |
| `log_order` | Records customer cake orders. |

## 7. Agents Used

### FAQ Agent
Handles customer questions related to:
- Bakery timings.
- Cake prices.
- Delivery information.
- Payment methods.
- Pickup details.
- Bakery policies.

### Order Agent
Handles customer cake orders by collecting the required details:
- Customer name.
- Cake item.
- Quantity.
- Pickup date.

After collecting the required information, the agent uses the order tool to record the order.

## 8. Technologies Used

- Python
- LangGraph
- LangChain
- LangChain Groq
- Pydantic
- Groq AI Model – `openai/gpt-oss-120b`
- Google Colab
- Jupyter Notebook

## 9. Installation and Execution

### Step 1: Open Google Colab

Visit https://colab.research.google.com/

### Step 2: Upload the Notebook

Upload `Day_6_LangGraph_All_in_One.ipynb` to Google Colab.

### Step 3: Run the Code

Execute the notebook's code cell. Required Python packages are installed automatically.

### Step 4: Enter the API Key

When prompted, enter your Groq API key.

Get your API key from:

https://console.groq.com/keys

### Step 5: Test the Chatbot

Try different customer messages and observe how the chatbot classifies and handles them.

**Important:** Keep your API key private. Never upload it to GitHub.

## 10. Example Inputs

Try the following messages:

1. Good morning!
2. What are your bakery opening timings?
3. What is the price of a chocolate cake?
4. Do you provide home delivery?
5. I want to order two cakes.
6. I am Ravi. I want to order two eggless plum cakes for 24 December.

The chatbot identifies the intent and routes the message to the appropriate agent.

## 11. Expected Output

The chatbot should:

- Identify the customer's intent.
- Route FAQ questions to the FAQ Agent.
- Route order requests to the Order Agent.
- Use the appropriate tools to retrieve information or record an order.
- Provide a general response for other messages.
- Display the execution results and recorded orders.

## 12. Key Concepts Learned

| Concept | Meaning |
|---|---|
| Workflow | A predefined sequence of operations. |
| Agent | An AI system that can decide actions and use tools. |
| State | Stores information shared across graph steps. |
| Node | A function or task in the graph. |
| Edge | Connects graph nodes. |
| Conditional Edge | Routes execution based on a condition. |
| Tool Calling | Allows an AI agent to use external functions. |
| Multi-Agent System | Multiple specialized agents work on different tasks. |

## 13. Future Improvements

- Connect the chatbot to a real bakery database.
- Add persistent order storage.
- Integrate online payment functionality.
- Add customer order tracking.
- Connect a real delivery service.
- Add an administrator dashboard.

## 14. Conclusion

This project demonstrates how to build a multi-agent chatbot using LangGraph. It combines intent classification, conditional routing, specialized agents, and tool calling to handle customer questions and cake orders.

Through this project, we learned how workflows and AI agents work together to build intelligent applications.

```

