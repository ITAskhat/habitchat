from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests

TOKEN = "8911546527:AAG69CACcALAIS1O6XosOsELIuMGMI4_zTg"

API = "http://127.0.0.1:8000/api/"

state = {}

keyboard = [
    ["➕ Добавить", "✅ Выполнено"],
    ["📋 Показать", "❌ Удалить"]
]

markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Бот привычек",
        reply_markup=markup
    )


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if text == "➕ Добавить":
        state[user_id] = "add"
        await update.message.reply_text("Напиши привычку:")
        return

    if text == "✅ Выполнено":
        state[user_id] = "done"
        await update.message.reply_text("Какую привычку выполнил?")
        return

    if text == "❌ Удалить":
        state[user_id] = "delete"
        await update.message.reply_text("Какую удалить?")
        return

    if text == "📋 Показать":
        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        if not habits:
            await update.message.reply_text("Нет привычек")
            return

        msg = "Привычки:\n"

        for h in habits:
            msg += f"{h['name']} — {h['count']} дней\n"

        await update.message.reply_text(msg)
        return

    user_state = state.get(user_id)

    if user_state == "add":
        requests.post(API + "add/", json={
            "user_id": user_id,
            "name": text
        })

        await update.message.reply_text(f"Добавлено: {text}")
        state[user_id] = None

    elif user_state == "done":
        requests.post(API + "done/", json={
            "user_id": user_id,
            "name": text
        })

        await update.message.reply_text(f"Отмечено: {text}")
        state[user_id] = None

    elif user_state == "delete":
        requests.post(API + "delete/", json={
            "user_id": user_id,
            "name": text
        })

        await update.message.reply_text(f"Удалено: {text}")
        state[user_id] = None


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, handle))

app.run_polling()