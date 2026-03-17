import os
from io import BytesIO
from flask import Flask, request

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials

# 🔐 TOKEN من Railway Environment Variables
TOKEN = os.getenv("8762987099:AAEB-3p9lVJ8tV7WnqZvHpuVUmUyDT7QUdo")

# 🔹 Flask app
app_web = Flask(__name__)

# 🔹 Google Drive Setup
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
SERVICE_ACCOUNT_FILE = 'credentials.json'

creds = Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)

drive_service = build('drive', 'v3', credentials=creds)

FOLDER_ID = "16puk4LSORc-REoQ3vxumuxpVP9KMiUAB"

# Telegram App
telegram_app = ApplicationBuilder().token(TOKEN).build()


# 🔹 Webhook route
@app_web.route(f"/webhook/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), telegram_app.bot)
    telegram_app.process_update(update)
    return "ok"


# 🚀 Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot is running on Railway!")


telegram_app.add_handler(CommandHandler("start", start))


# 🔥 Run server
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app_web.run(host="0.0.0.0", port=port)