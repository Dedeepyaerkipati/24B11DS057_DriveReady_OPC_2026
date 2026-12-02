# SmartPharm AI — Day 4

## Work completed
**Pharmacy tools, structured output and audit logging**

## Objective
Give the SmartPharm agent access to defined Python tools and validate structured information before recording demo events.

## Tasks performed
1. Installed the required LangChain/Groq and data-validation packages and connected to Groq.
2. Created fictional pharmacy inventory records.
3. Prepared an audit-log destination using Google Sheets when Colab authorization is available, with CSV fallback.
4. Defined structured output with Pydantic models.
5. Created tools for checking medicine stock, listing batches nearing expiry and estimating remaining supply from supplied usage information.
6. Created a pharmacy-operations agent that can call the defined tools.
7. Tested individual tools directly with demo inputs.

## Files / code
Notebook: `SmartPharm_AI_Day_4.ipynb`

## How to run
1. Open the notebook in Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets and enable Notebook access.
3. Run cells in order.
4. If prompted, complete Google authorization; if it is unavailable, use the notebook's CSV fallback.
5. Run the direct tool tests and inspect the generated demo log.

## Result
The agent can call defined pharmacy-operation tools, structured data is validated with Pydantic, and demo events can be logged to Google Sheets or CSV. This notebook does not send customer messages.

## Safety notes
Stock and batch records are fictional. A refill estimate is only a calculation based on provided usage information; it is not a medical recommendation. No medicine substitution or patient notification is performed automatically.
