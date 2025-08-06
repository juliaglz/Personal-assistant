import os
import asyncio
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from run_agent import run_agent_with_prompt


load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    await update.message.reply_text("🧠 Pensando...")
    
    # Enviamos el mensaje del usuario al agente
    response = await run_agent_with_prompt(user_message)

    await update.message.reply_text(response or "❌ No se obtuvo respuesta.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Bot corriendo... Ctrl+C para detener.")
    app.run_polling()
