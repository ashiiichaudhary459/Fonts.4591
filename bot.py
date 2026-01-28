
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN = os.getenv("8550870121:AAHnXMHiLnKPU83f2pyrfv0Bir9hKEQ9wGs")

FONTS = [
    lambda t: f"⎯꯭̽𓆩 {t} 𓆪꯭̽⎯🍁",
    lambda t: f"𓂃͙͘𝀘 {t} 𓆩𓂍𓆪",
    lambda t: f"◄⏤🌑 {t} 🌼⏤►",
    lambda t: f"❖ {t.upper()} ❖",
    lambda t: f"★彡 {t} 彡★",
    lambda t: f"꧁༒ {t} ༒꧂",
]

user_data = {}

def keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Back", callback_data="back"),
         InlineKeyboardButton("➡️ Next", callback_data="next")],
        [InlineKeyboardButton("📋 Copy", callback_data="copy")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✨ Stylish Text Generator\nSend any text")

async def generate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    uid = update.effective_user.id
    user_data[uid] = {"text": text, "index": 0}
    await update.message.reply_text(f"✨ Preview\n\n{FONTS[0](text)}", reply_markup=keyboard())

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    if uid not in user_data:
        return
    data = user_data[uid]
    text, index = data["text"], data["index"]
    if q.data == "next":
        index = (index + 1) % len(FONTS)
    elif q.data == "back":
        index = (index - 1) % len(FONTS)
    elif q.data == "copy":
        await q.message.reply_text(FONTS[index](text))
        return
    user_data[uid]["index"] = index
    await q.edit_message_text(f"✨ Preview\n\n{FONTS[index](text)}", reply_markup=keyboard())

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, generate))
    app.add_handler(CallbackQueryHandler(buttons))
    print("🔥 Bot Running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
