import asyncio
import random
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot cholche! Hi 👋\nSignal pete /signal likho")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pairs = ["EUR/USD", "GBP/USD", "USD/JPY"]
    pair = random.choice(pairs)
    direction = random.choice(["BUY 📈", "SELL 📉"])
    await update.message.reply_text(f"📊 SIGNAL\n\nPair: {pair}\nDirection: {direction}\nTime: 15M")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot is running...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.set_event_loop(asyncio.new_event_loop())
    asyncio.get_event_loop().run_until_complete(main())
