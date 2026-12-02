# SmartPharm AI — Day 1

## Work completed
**First Groq API call and SmartPharm AI system prompt**

## Objective
Connect a Python notebook to Groq, provide the model with SmartPharm AI instructions, and send the first pharmacy-operations question.

## Tasks performed
1. Installed the `openai` Python package.
2. Loaded `GROQ_API_KEY` securely from Google Colab Secrets.
3. Connected to Groq using the OpenAI-compatible client and the `openai/gpt-oss-20b` model.
4. Created a system prompt describing SmartPharm AI's role and boundaries.
5. Implemented `ask_smartpharm()` to send a question and return the model's response.
6. Tested questions about pharmacy operations, expiry monitoring, refill estimates and dosage safety.

## Files / code
Notebook: `SmartPharm_AI_Day_1.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. In Colab Secrets, add `GROQ_API_KEY`, paste your Groq key and enable Notebook access.
3. Run the notebook cells from top to bottom.
4. Check that the connection message and test responses appear.

## Result
Python can send a request to the Groq chat model using SmartPharm AI's system instructions. At this stage, the assistant does not yet have conversation memory or callable pharmacy tools.

## Safety notes
Use fictional demonstration information only. The assistant must not diagnose, prescribe, recommend a medicine or dosage, or change treatment. Prescription details require pharmacist verification, and patient-facing reminders require pharmacist approval.
