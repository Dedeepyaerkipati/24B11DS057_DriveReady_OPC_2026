# SmartPharm AI — Day 3

## Work completed
**First LangChain assistant and basic agent**

## Objective
Rebuild the SmartPharm assistant using LangChain components and introduce the chain and basic agent concepts.

## Tasks performed
1. Installed `langchain` and `langchain-groq`.
2. Loaded the Groq API key from Colab Secrets and initialized the `ChatGroq` model.
3. Created a SmartPharm system prompt and prompt template.
4. Connected the prompt template and language model in a chain.
5. Tested the assistant with fictional pharmacy-workflow questions.
6. Added conversation history for the notebook session.
7. Created a basic agent as an introduction to agent execution; this day's basic agent does not yet use pharmacy tools.

## Files / code
Notebook: `SmartPharm_AI_Day_3.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. Confirm `GROQ_API_KEY` is present in Colab Secrets with Notebook access enabled.
3. Run all cells in order.
4. Check the chain test responses and basic agent output.

## Result
The assistant is implemented with LangChain's Groq chat model, prompt template, chain, conversation history and a basic agent. The next day adds tools so an agent can interact with fictional pharmacy records.

## Safety notes
The assistant is for pharmacy operations, not medical decision-making. It must not diagnose, prescribe, recommend substitutions or change dosage. Use fictional demo records only.
