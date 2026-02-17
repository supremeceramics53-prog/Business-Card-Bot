import os
import json
import base64
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from groq import Groq
import gspread
from oauth2client.service_account import ServiceAccountCredentials

print("🚀 Visiting Card Bot Starting...")

TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API = os.getenv("GROQ_API_KEY")
GOOGLE_CREDS = os.getenv("GOOGLE_CREDENTIALS")

groq_client = Groq(api_key=GROQ_API)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        file = await update.message.photo[-1].get_file()
        file_url = file.file_path

        image_bytes = requests.get(file_url).content
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        response = groq_client.chat.completions.create(
            model="llama-3.2-90b-vision-preview",
