from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import datetime
import os
import re

TELEGRAM_TOKEN = "8655458808:AAHmX3owSD3Ih8_fAt-hSHbga2ZRq12wPYo"

MEMORY_FILE = "memory.txt"

# ---------------- MEMORY ----------------
def save_memory(text):
    with open(MEMORY_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")

def read_memory():
    if not os.path.exists(MEMORY_FILE):
        return "Nothing saved."
    return open(MEMORY_FILE, "r", encoding="utf-8").read()

# ---------------- SAFE MATH ----------------
def math_solver(text):
    if re.fullmatch(r"[0-9+\-*/(). ]+", text):
        try:
            return str(eval(text))
        except:
            return "Math error"
    return None

# ---------------- BOT ----------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()

    reply = None

    # TIME
    if "time" in text:
        reply = f"Current time: {datetime.datetime.now()}"

    # MATH
    elif math_solver(text):
        reply = math_solver(text)

    # MEMORY SAVE
    elif text.startswith("remember"):
        save_memory(text.replace("remember", "").strip())
        reply = "Saved."

    # MEMORY READ
    elif "what do you remember" in text:
        reply = read_memory()

    # DEFAULT (NO AI = NO RANDOMNESS)
    else:
        reply = (
            "I can help with:\n"
            "- math (e.g. 2+2)\n"
            "- time\n"
            "- memory (remember ...)\n"
            "- ask specific questions"
        )

    await update.message.reply_text(reply)

# ---------------- RUN ----------------
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("STABLE ASSISTANT RUNNING (NO RANDOM AI)")
app.run_polling()