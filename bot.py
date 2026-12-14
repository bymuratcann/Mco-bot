Poke 🌴:
import asyncio

import logging

import os

import sys

import google.generativeai as genai

from telegram import Update

from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)

logger = logging.getLogger("mco-bot")

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash").strip()

SYSTEM_RULES = (

"Sen MCO Obsidian Quantitative Terminal asistanisin. "

"Sadece kullanicinin sagladigi resmi istatistik ve oran verilerini analiz et. "

"Uydurma veri veya hayali fikstur uretme."

)

if not TELEGRAM_BOT_TOKEN or not GEMINI_API_KEY:

sys.exit("Eksik token veya api key.")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(model_name=GEMINI_MODEL, system_instruction=SYSTEM_RULES)

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

await update.message.reply_text("MCO Terminal devrede. Veri veya gorsel gonderin.")

async def text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

text = (update.message.text or "").strip()

if not text:

return

res = model.generate_content(text)

await update.message.reply_text(res.text[:4000])

async def photo_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

photo = update.message.photo[-1]

tg_file = await context.bot.get_file(photo.file_id)

image_bytes = bytes(await tg_file.downloadₐₛ_bytearray())

prompt = update.message.caption or "Gorseldeki verileri analiz et."

parts = [prompt, {"mime_type": "image/jpeg", "data": image_bytes}]

res = model.generate_content(parts)

await update.message.reply_text(res.text[:4000])

def main():

app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start_command))

app.add_handler(MessageHandler(filters.PHOTO, photo_message))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_message))

app.run_polling(allowed_updates=Update.ALL_TYPES)

main()
