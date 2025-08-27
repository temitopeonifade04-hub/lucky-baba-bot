import os
import random
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz

BOT_TOKEN = os.getenv("BOT_TOKEN")

# Function to generate lucky numbers
def generate_lucky_numbers():
    return sorted(random.sample(range(1, 91), 5))

# Command handler: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎲 Welcome to Lucky Baba Bot!\nUse /tips to get today's lucky numbers.")

# Command handler: /tips
async def tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    numbers = generate_lucky_numbers()
    await update.message.reply_text(f"🍀 Today's Lucky Numbers: {numbers}")

# Scheduled daily tips
async def send_daily_tips(app):
    chat_id = os.getenv("CHAT_ID")  # Optional broadcast setup
    if chat_id:
        numbers = generate_lucky_numbers()
        await app.bot.send_message(chat_id=chat_id, text=f"🔔 Daily Lucky Numbers: {numbers}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("tips", tips))

    # Scheduler for 9AM Lagos time
    scheduler = AsyncIOScheduler(timezone=pytz.timezone("Africa/Lagos"))
    scheduler.add_job(send_daily_tips, "cron", hour=9, args=[app])
    scheduler.start()

    print("✅ Lucky Baba Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
