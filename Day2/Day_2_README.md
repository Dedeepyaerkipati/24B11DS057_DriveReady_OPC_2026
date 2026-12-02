# SmartPharm AI — Day 2

## Work completed
**Prompting, intent classification, Python data structures and temporary conversation memory**

## Objective
Improve the assistant's instructions and introduce Python features used to manage pharmacy-operation requests and short conversations.

## Tasks performed
1. Installed the API package and connected to Groq using the Colab secret.
2. Created a few-shot intent classifier with four labels: `inventory`, `expiry`, `refill` and `other`.
3. Added fictional pharmacy stock records using Python dictionaries.
4. Converted a sample event to JSON.
5. Created helper functions with type hints to read demo stock.
6. Added a decorator for simple function-call logging.
7. Implemented bounded conversation history so only recent messages are retained.
8. Added input validation and exception handling for API errors.
9. Included an optional interactive chat loop; type `exit`, `quit` or `bye` to stop it.

## Files / code
Notebook: `SmartPharm_AI_Day_2.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. Add or reuse `GROQ_API_KEY` in Colab Secrets and enable Notebook access.
3. Run cells from top to bottom.
4. Test the sample classification and stock lookup.
5. Run the optional interactive loop separately if you want to chat.

## Result
The notebook demonstrates few-shot classification, dictionaries, JSON conversion, functions, decorators, temporary bounded conversation memory and error handling. Memory is held in the running Python session and is cleared when the runtime restarts.

## Safety notes
Inventory values are fictional demo data. Do not enter real patient information. Refill estimates require pharmacist-verified usage information and are not treatment instructions.
