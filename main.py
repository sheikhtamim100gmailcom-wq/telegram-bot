import random
import os
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("BOT_TOKEN")

PAIRS = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/GBP", "USD/CAD", "GBP/JPY", "EUR/JPY"]

def make_signal(pair):
    direction = random.choice(["UP 🟢 CALL", "DOWN 🔴 PUT"])
    now = datetime.now() + timedelta(minutes=1)
    entry = now.strftime("%H:%M")
    return f"📊 QUOTEX SIGNAL\n\nPair: {pair}\nDirection: {direction}\nEntry Time: {entry}\nExpiry: 1 MIN\n\n⚠️ Demo তে আগে টেস্ট করো"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Quotex Bot Ready ✅\n\n/signal লিখো - সিগন্যাল পাবা\nবা Pair লিখো যেমন: EURUSD")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pair = random.choice(PAIRS)
    await update.message.reply_text(make_signal(pair))

async def pair_signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.upper().replace("/", "").replace(" ", "")
    for p in PAIRS:
        if p.replace("/", "") == text:
            await update.message.reply_text(make_signal(p))
            return

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, pair_signal))
    print("Quotex Bot is running...")
    app.run_polling()
