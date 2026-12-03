
import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# Load secret token from .env
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


# Welcome message
async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Welcome to MediMate Pharmacy Assistant! 💊\n\n"
        "I can help you with pharmacy information "
        "and medicine availability requests.\n\n"
        "How can I help you today?"
    )


# Display Telegram chat ID
async def myid(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    chat_id = update.effective_chat.id

    await update.message.reply_text(
        f"Your Telegram Chat ID is: {chat_id}"
    )


# Reply to normal text messages
async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.message.text

    await update.message.reply_text(
        f"You said: {message}\n\n"
        "Thank you for contacting MediMate! "
        "I will help you with your pharmacy request."
    )


# Start the bot
def main():

    if not TOKEN:
        raise ValueError(
            "TELEGRAM_BOT_TOKEN is missing from .env"
        )

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("MediMate Pharmacy Assistant is running!")

    app.run_polling()


if __name__ == "__main__":
    main()
