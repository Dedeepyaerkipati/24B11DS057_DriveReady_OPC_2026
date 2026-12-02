# SmartPharm AI — Day 6

## Work completed
**LangGraph workflow, intent routing and specialist pharmacy agents**

## Objective
Combine the earlier concepts into a workflow that classifies a pharmacy request and routes it to the appropriate specialist agent or safe hand-off.

## Tasks performed
1. Installed LangChain, Groq, LangGraph, ChromaDB and Pydantic.
2. Connected to Groq using the Colab secret.
3. Created fictional pharmacy inventory and workflow-knowledge records.
4. Defined tools for inventory lookup, expiry listing and refill estimation.
5. Created specialist agents for inventory, expiry, refill and workflow-knowledge requests.
6. Defined shared LangGraph state and a structured request-intent model.
7. Added intent classification, workflow nodes and conditional routing.
8. Built and compiled the LangGraph workflow.
9. Tested inventory, expiry, refill, knowledge, prescription-review and general requests.

## Files / code
Notebook: `SmartPharm_AI_Day_6.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets and enable Notebook access.
3. Run all cells in order.
4. Review the output for each built-in test request.
5. Use the final input cell to try another SmartPharm request.

## Result
A LangGraph workflow classifies requests and routes them through specialist nodes for inventory, expiry, refill and workflow knowledge. Prescription-review requests are handed to a pharmacist instead of being autonomously interpreted as a clinical decision.

## Safety notes
This is a demonstration workflow, not a production pharmacy system. Use fictional records only. Prescription extraction and interpretation require pharmacist verification; refill estimates are not treatment instructions; patient-facing actions require approval.
