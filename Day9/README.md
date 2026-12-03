# SmartPharm AI – Day 9
## Telegram Integration, Google Sheets and Email Automation

**Project:** SmartPharm AI  
**Tagline:** AI-Powered Pharmacy Operations & Patient Retention Management System  
**Module:** Day 9 – Telegram Bot, Human Approval, Google Sheets and Gmail Integration

---

## 1. Project Overview

SmartPharm AI is an AI-powered pharmacy operations and customer support management system designed to reduce repetitive administrative work in pharmacies.

In the previous stages, the project introduced AI agents, specialized pharmacy agents, workflow orchestration, shared state and human-in-the-loop approval.

In Day 9, the system is extended with external integrations to make the workflow more accessible and practical.

The project introduces:

- Telegram integration for customer interaction.
- AI-powered message processing using the existing multi-agent team.
- Pharmacist or owner approval through Telegram buttons.
- Google Sheets integration for recording approved requests.
- Gmail integration for email notifications.
- CSV storage as a fallback option.

The main objective is to connect the AI workflow with communication and storage services.

## 2. Problem Statement

Pharmacy owners and staff often depend on manual communication and record maintenance.

Some common challenges include:

- Handling repeated customer enquiries.
- Manually forwarding requests to pharmacy staff.
- Checking and updating customer service records.
- Informing customers about request status.
- Maintaining separate records for different activities.
- Spending time on repetitive communication.

SmartPharm AI addresses these challenges by connecting its multi-agent system to Telegram, Google Sheets and Gmail.

## 3. Objectives

The main objectives of Day 9 are:

1. Create a Telegram bot for customer interaction.
2. Receive and process customer messages asynchronously.
3. Connect Telegram messages to the existing multi-agent workflow.
4. Introduce pharmacist approval using interactive Telegram buttons.
5. Record approved requests in Google Sheets.
6. Maintain CSV fallback storage.
7. Send email notifications through Gmail.
8. Understand asynchronous programming.
9. Integrate external services using API credentials.
10. Extend the pharmacy automation workflow beyond the local Python application.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | Language model access |
| LangChain | Agent and tool integration |
| LangGraph | Multi-agent workflow orchestration |
| Telegram Bot API | Customer interaction and approval buttons |
| python-telegram-bot | Telegram bot integration |
| Google Sheets API | Request storage |
| gspread | Google Sheets interaction |
| Gmail SMTP | Email notifications |
| asyncio | Asynchronous execution |
| Pydantic | Structured data validation |
| CSV | Fallback request storage |
| dotenv | Environment variable management |

## 5. System Architecture

Day 9 connects the existing SmartPharm AI multi-agent system with external communication and storage services.

### Architecture Diagram

```text
              Customer
                  |
                  v
            Telegram Bot
                  |
                  v
           Customer Message
                  |
                  v
          Supervisor Agent
                  |
          Intent Identification
                  |
          +-------+-------+
          |               |
          v               v
    Patient Support   Inventory Agent
        Agent              |
          |                |
          +-------+--------+
                  |
                  v
          Pharmacy Request
                  |
                  v
          Pharmacist Approval
             (Telegram)
                  |
             +----+----+
             |         |
           Approve   Reject
             |         |
             v         v
       Google Sheets  Stop
       or CSV Fallback
             |
             v
        Gmail Notification
             |
             v
        Telegram Response
```

The actual routing and notification behavior depends on the configured tools and workflow.

## 6. Complete Workflow Explanation

### Step 1: Customer Sends a Telegram Message

The customer opens the SmartPharm AI Telegram bot and sends a pharmacy-related enquiry.

Examples:

- "Is paracetamol available?"
- "What are your pharmacy timings?"
- "I want to enquire about a medicine."
- "I need help with a pharmacy service request."

The Telegram bot receives the message.

### Step 2: Telegram Message Handler

The bot uses message handlers to receive and process incoming messages.

The handler extracts the message text and the Telegram user's conversation identifier.

The message is then forwarded to the existing multi-agent system.

### Step 3: Connect Telegram with the Multi-Agent System

The bot invokes the existing workflow through the team execution function.

The multi-agent system processes the message using:

- Supervisor Agent.
- Patient Support Agent.
- Inventory Agent.
- Pharmacy Operations Agent.

The Supervisor identifies the user's intent and routes the message to the appropriate specialist.

### Step 4: Asynchronous Execution

Telegram bot operations use asynchronous programming.

Python's `async` and `await` allow the bot to handle incoming updates without blocking the entire application.

For synchronous agent execution, `asyncio.to_thread()` can run the workflow in a separate thread.

Example:

```python
result = await asyncio.to_thread(
    run_team,
    message,
    thread_id
)
```

This allows the asynchronous Telegram handler to wait for the agent workflow without directly blocking the event loop.

### Step 5: Pharmacist Approval Using Telegram Buttons

When a request requires human approval, the bot sends the request details to the authorized pharmacist or owner.

The message contains two interactive buttons:

- Approve
- Reject

The pharmacist reviews the request and selects an action.

The bot receives the button interaction through a callback query handler.

If approved, the request proceeds to the recording stage.

If rejected, it must not be recorded as an approved request.

This maintains human oversight over sensitive pharmacy operations.

### Step 6: Google Sheets Integration

Google Sheets is used as an external storage system for approved service requests.

The project uses the `gspread` Python library to communicate with Google Sheets.

The service account credentials are configured separately.

The application can:

- Connect to a Google spreadsheet.
- Open the required worksheet.
- Append approved request records.
- Retrieve stored records.
- Update relevant cells when the workflow requires it.

A typical request record may contain:

| Field | Description |
|---|---|
| Request ID | Unique request identifier |
| Customer | Customer reference or name |
| Request Type | Type of pharmacy enquiry |
| Medicine | Medicine mentioned, if applicable |
| Status | Approval or processing status |
| Date | Request creation date |

Only necessary information should be stored.

### Step 7: CSV Fallback Storage

If Google Sheets is not configured or unavailable, the project can use CSV storage as a fallback.

The adapter pattern allows the application to preserve a common storage interface while switching between storage implementations.

For example:

```text
          Approved Request
                 |
                 v
          Storage Adapter
                 |
           +-----+-----+
           |           |
           v           v
      Google Sheets   CSV
```

This allows the application to continue using local storage when the external spreadsheet integration is unavailable, provided the fallback is configured and the write succeeds.

### Step 8: Gmail Integration

Gmail SMTP is used to send email notifications.

For example, an email can be sent to the authorized staff member when an approved request is recorded.

The application uses Python's email and SMTP libraries.

The email process generally includes:

1. Creating an email message.
2. Setting the sender and recipient.
3. Adding a subject and message body.
4. Connecting to Gmail SMTP.
5. Authenticating securely.
6. Sending the email.

Email notifications should not expose unnecessary customer or prescription information.

### Step 9: Final Response

After processing the request, the bot returns an appropriate response through Telegram.

For example:

- Request submitted for pharmacist review.
- Request approved and recorded.
- Request rejected.
- Request could not be recorded.

The response should accurately reflect the actual result of the workflow.

## 7. Telegram Bot Implementation

Telegram integration makes SmartPharm AI accessible through a familiar messaging platform.

### Important Components

| Component | Purpose |
|---|---|
| `Application` | Creates the Telegram bot application |
| `CommandHandler` | Handles commands such as `/start` |
| `MessageHandler` | Handles customer messages |
| `filters` | Selects the types of incoming messages |
| `CallbackQueryHandler` | Handles interactive button responses |
| `InlineKeyboardButton` | Creates approval and rejection buttons |
| `InlineKeyboardMarkup` | Organizes the buttons |
| `query.answer()` | Acknowledges a button interaction |
| `query.edit_message_text()` | Updates the original bot message |

### Example Telegram Interaction

```text
Customer:
Is the medicine available?

SmartPharm AI:
Your enquiry has been received.
Please wait while we check the available information.

Pharmacist Approval:
A request requires your review.

[ APPROVE ] [ REJECT ]

After pharmacist decision:

SmartPharm AI:
Your request has been reviewed.
Please contact the pharmacy for further assistance.
```

The example represents the intended interaction. Actual responses depend on the implemented workflow and inventory data.

## 8. Google Sheets Integration

Google Sheets provides a simple way for pharmacy staff to view and manage recorded requests.

### Setup Requirements

1. Create a Google Cloud project.
2. Enable the Google Sheets API.
3. Create a service account.
4. Download its JSON credentials.
5. Share the target spreadsheet with the service account email.
6. Configure the application to access the spreadsheet.

### Important gspread Operations

| Function | Purpose |
|---|---|
| `gspread.service_account()` | Authenticates using service account credentials |
| `open()` | Opens a spreadsheet |
| `worksheet()` | Selects a worksheet |
| `append_row()` | Adds a new record |
| `get_all_records()` | Retrieves spreadsheet records |
| `update_cell()` | Updates a specific cell |

The service account credentials file must remain private and must never be uploaded to a public GitHub repository.

## 9. Gmail Integration

Gmail integration provides an additional notification channel.

### Main Components

| Component | Purpose |
|---|---|
| `EmailMessage` | Creates an email message |
| `set_content()` | Adds the email body |
| `SMTP_SSL` | Establishes a secure SMTP connection |
| `login()` | Authenticates the email account |
| `send_message()` | Sends the email |

For Gmail authentication, use an appropriate app password when required by the account configuration.

Never store email passwords or app passwords directly in source code.

## 10. Asynchronous Programming

Asynchronous programming is important when building bots that need to handle multiple interactions.

Day 9 introduces the following concepts:

**`async def`**

Defines an asynchronous function.

**`await`**

Waits for an asynchronous operation to complete.

**`asyncio`**

Provides tools for asynchronous programming.

**`asyncio.to_thread()`**

Runs a synchronous function in a separate thread so it does not directly block the asynchronous event loop.

These concepts help the Telegram bot remain responsive while the AI workflow is processing requests.

## 11. Adapter Pattern

The adapter pattern helps the application work with different storage systems through a common interface.

In SmartPharm AI, the request-saving functionality can use either Google Sheets or CSV storage.

```text
        Pharmacy Operations
                 |
                 v
          save_approved_request()
                 |
                 v
          Storage Adapter
                 |
          +------+------+
          |             |
          v             v
     Google Sheets     CSV
```

The main advantage is that the workflow does not need to be redesigned every time the storage method changes.

## 12. Project Folder Structure

The Day 9 implementation uses the following project organization:

```text
Day9/
│
├── app.py
├── agents.py
├── team.py
├── tools.py
├── graph.py
├── bot.py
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
| `app.py` | Application entry point |
| `agents.py` | Configures the specialized agents |
| `team.py` | Coordinates the Supervisor and agent team |
| `tools.py` | Pharmacy tools, storage and integration functions |
| `graph.py` | LangGraph workflow and state management |
| `bot.py` | Telegram bot, message handlers and approval buttons |
| `requirements.txt` | Python dependencies |
| `.env.example` | Example environment configuration |
| `.gitignore` | Prevents secrets and unnecessary files from being committed |
| `data/` | Local request storage |
| `tests/` | Test scenarios |

## 13. Environment Configuration

The application requires private credentials for external services.

Create a `.env` file in the project directory.

Example:

```env
GROQ_API_KEY=your_groq_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
OWNER_CHAT_ID=your_authorized_owner_chat_id
GOOGLE_SHEET_NAME=your_spreadsheet_name
GOOGLE_CREDENTIALS_FILE=credentials.json
GMAIL_ADDRESS=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
```

Use only the variables required by the actual implementation.

**Security rules:**

- Never commit `.env`.
- Never commit `credentials.json`.
- Never publish Telegram bot tokens.
- Never expose Gmail app passwords.
- Keep `.env.example` limited to placeholder values.
- Rotate any credential that has accidentally been exposed.

## 14. Installation and Execution

### Prerequisites

- Python installed.
- VS Code or another Python editor.
- Groq API key.
- Telegram bot token.
- Google Cloud service account, if using Sheets.
- Gmail app password, if using email notifications.

### Step 1: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 2: Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Configure Credentials

Create the `.env` file and enter the required credentials.

Place the Google service account credentials file in the configured location if Google Sheets integration is enabled.

### Step 5: Run the Telegram Bot

```powershell
python bot.py
```

Open Telegram, find your bot and send:

```text
/start
```

Then send a pharmacy-related test message.

Keep the terminal running while testing the bot.

## 15. Test Scenarios

| Test Case | Input / Action | Expected Result |
|---|---|---|
| TC01 | Send `/start` | Bot responds with a welcome message |
| TC02 | Send a pharmacy enquiry | Message is passed to the agent team |
| TC03 | Ask about medicine availability | Inventory workflow handles the enquiry |
| TC04 | Submit a service request | Request is prepared for review |
| TC05 | Press Approve | Request proceeds to storage |
| TC06 | Press Reject | Request is not recorded as approved |
| TC07 | Check Google Sheets | Successfully saved approved request is visible |
| TC08 | Disable Sheets configuration | CSV fallback is used if configured |
| TC09 | Trigger an email notification | Configured recipient receives an email |
| TC10 | Send multiple messages | Bot handles incoming updates without blocking its event loop |

## 16. Key Concepts Learned

**Telegram Bot Integration:** Connecting an AI application to a messaging platform.

**Message Handlers:** Processing incoming customer messages.

**Callback Queries:** Handling button interactions in Telegram.

**Asynchronous Programming:** Executing non-blocking operations using `async` and `await`.

**Thread Execution:** Running synchronous agent functions through `asyncio.to_thread()`.

**Google Sheets API:** Connecting the application to spreadsheet storage.

**Service Account Authentication:** Authenticating an application to access Google services.

**SMTP:** Sending email notifications.

**Adapter Pattern:** Supporting multiple storage systems through a common interface.

**Fallback Storage:** Using local CSV storage when the configured external storage is unavailable.

## 17. Security and Pharmacy Safety

Since SmartPharm AI is designed for pharmacy operations, privacy and safety are essential.

- Use fictional customer information for demonstrations.
- Restrict approval actions to an authenticated and authorized pharmacist or owner.
- Validate Telegram callback data and verify the request belongs to a pending approval.
- Do not trust a button click alone as proof of pharmacist identity.
- Do not expose customer information in public Telegram messages.
- Obtain consent before sending customer notifications.
- Avoid storing unnecessary prescription or health information in Google Sheets.
- Verify prescriptions and medicine details through qualified pharmacy staff.
- Never allow AI to independently prescribe medicines, change dosages or approve substitutions.
- Keep credentials outside source code and public repositories.

A demonstration using Telegram and sample data is not automatically suitable for handling real patient information. Production use requires appropriate privacy, security and regulatory safeguards.


## 18. Future Enhancements

1. Add a secure pharmacist dashboard.
2. Store pending approvals in a persistent database.
3. Add customer refill reminders with consent.
4. Integrate inventory and expiry monitoring.
5. Add prescription image extraction with pharmacist verification.
6. Introduce secure customer notifications.
7. Add role-based access for pharmacists and owners.
8. Integrate a production-grade pharmacy database.
9. Add analytics for pharmacy operations.
10. Deploy the application using secure cloud infrastructure.

## 19. Conclusion

Day 9 extends SmartPharm AI into an integrated pharmacy automation prototype.

The system connects Telegram for customer communication, the multi-agent team for intelligent task processing, human approval for sensitive requests, Google Sheets or CSV for request storage, and Gmail for notifications.

This demonstrates how AI agents can interact with external services and automate multiple administrative steps while maintaining human supervision.

**SmartPharm AI – Making Pharmacy Operations Smarter, Safer and More Efficient.**
