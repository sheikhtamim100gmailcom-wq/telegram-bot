import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot cholche! Hi 👋\nSignal pete /signal likho")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pairs = ["EUR/USD", "GBP/USD", "USD/JPY"]
    pair = random.choice(pairs)
    direction = random.choice(["BUY 📈", "SELL 📉"])
    
    await update.message.reply_text(
        f"📊 SIGNAL\n\n"
        f"Pair: {pair}\n"
        f"Direction: {direction}\n"
        f"Time: 15M\n\n"
        f"⚠️ Eta demo signal, real trade er age nije check kore nio"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("signal", signal))

print("Bot is running...")
app.run_polling()
