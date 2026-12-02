# SmartPharm AI — Day 5

## Work completed
**Conversation memory, ChromaDB, embeddings and retrieval-augmented generation (RAG)**

## Objective
Allow SmartPharm AI to retrieve relevant pharmacy-workflow notes by meaning and generate answers grounded in those notes.

## Tasks performed
1. Installed the required LangChain, Groq and ChromaDB packages and connected to the model.
2. Split SmartPharm workflow guidance into small knowledge chunks, with one main idea per chunk.
3. Stored the chunks in a ChromaDB collection using embeddings.
4. Implemented semantic retrieval to find the most relevant workflow notes for a question.
5. Built a RAG answer function: retrieve relevant notes, add them to the prompt, then generate a grounded answer.
6. Exposed knowledge retrieval as a tool for the agent.
7. Added thread-based conversation memory for the agent.

## Files / code
Notebook: `SmartPharm_AI_Day_5.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets and enable Notebook access.
3. Run cells from top to bottom.
4. Allow the ChromaDB embedding model to download if it is requested on first use.
5. Test retrieval and RAG with questions about prescription verification, refill estimates, reminders, expiry and inventory workflows.

## Result
The notebook demonstrates chunking, embeddings, ChromaDB semantic search, grounded RAG answers, a retrieval tool and thread-based conversation memory. The ChromaDB collection is in-memory and resets when the runtime restarts.

## Safety notes
The knowledge chunks are prototype workflow policies, not medical guidelines. Answers must not diagnose, prescribe or change dosage. If the knowledge base does not support an answer, the assistant should say so rather than guess.
