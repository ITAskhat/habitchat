from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests

TOKEN = "token"

API = "http://127.0.0.1:8000/api/"

state = {}

keyboard = [
    ["➕ Добавить", "✅ Выполнено"],
    ["📋 Показать", "❌ Удалить"],
    ["📊 Статистика"],
    ["ℹ️ Помощь", "👤 Профиль"],
    ["🎯 Цель"]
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
    
    if text == "⬅️ Назад":

        state[user_id] = None

        await update.message.reply_text(
            "Главное меню",
            reply_markup=markup
        )

        return

    if text == "➕ Добавить":
        state[user_id] = "add"
        await update.message.reply_text("Напиши привычку:")
        return

    if text == "✅ Выполнено":

        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        if not habits:
            await update.message.reply_text("❌ Нет привычек")
            return

        buttons = []

        for h in habits:
            buttons.append([KeyboardButton(h["name"])])

        buttons.append([KeyboardButton("⬅️ Назад")])

        markup_habits = ReplyKeyboardMarkup(
            buttons,
            resize_keyboard=True
        )

        state[user_id] = "done"

        await update.message.reply_text(
            "✅ Выбери привычку:",
            reply_markup=markup_habits
        )

        return

    if text == "❌ Удалить":

        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        if not habits:
            await update.message.reply_text("❌ Нет привычек")
            return

        buttons = []

        for h in habits:
            buttons.append([KeyboardButton(h["name"])])

        buttons.append([KeyboardButton("⬅️ Назад")])

        markup_habits = ReplyKeyboardMarkup(
            buttons,
            resize_keyboard=True
        )

        state[user_id] = "delete"

        await update.message.reply_text(
            "❌ Выбери привычку для удаления:",
            reply_markup=markup_habits
        )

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

    if text == "📊 Статистика":

        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        if not habits:
            await update.message.reply_text("❌ Нет привычек")
            return

        total_habits = len(habits)

        total_done = 0

        best_habit = habits[0]["name"]
        best_count = habits[0]["count"]

        for h in habits:

            total_done += h["count"]

            if h["count"] > best_count:
                best_count = h["count"]
                best_habit = h["name"]

        msg = (
            f"📊 Статистика:\n\n"
            f"📌 Всего привычек: {total_habits}\n"
            f"🔥 Всего выполнено: {total_done}\n"
            f"🏆 Лучшая привычка: {best_habit} ({best_count})"
        )

        await update.message.reply_text(msg)

        return
    
    if text == "ℹ️ Помощь":

        msg = (
            "📌 Команды бота:\n\n"
            "➕ Добавить привычку\n"
            "✅ Выполнить привычку\n"
            "❌ Удалить привычку\n"
            "📋 Показать привычки\n"
            "📊 Статистика\n"
            "👤 Профиль\n"
            "🎯 Цель"
        )

        await update.message.reply_text(msg)

        return
    
    if text == "👤 Профиль":

        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        total_habits = len(habits)

        total_done = 0

        for h in habits:
            total_done += h["count"]

        msg = (
            f"👤 Профиль\n\n"
            f"🆔 ID: {user_id}\n"
            f"📌 Привычек: {total_habits}\n"
            f"🔥 Выполнений: {total_done}"
        )

        await update.message.reply_text(msg)

        return
        
        
    if text == "🎯 Цель":

        res = requests.get(API, params={"user_id": user_id})
        habits = res.json()

        total_done = 0

        for h in habits:
            total_done += h["count"]

        goal = 30

        percent = int((total_done / goal) * 100)

        if percent > 100:
            percent = 100

        msg = (
            f"🎯 Цель: {goal} выполнений\n\n"
            f"📈 Прогресс: {total_done}/{goal}\n"
            f"🔥 Выполнено: {percent}%"
        )

        await update.message.reply_text(msg)

        return
    
    
    user_state = state.get(user_id)

    if user_state == "add":

        if text in [
            "➕ Добавить",
            "✅ Выполнено",
            "❌ Удалить",
            "📋 Показать",
            "📊 Статистика",
            "ℹ️ Помощь",
            "👤 Профиль",
            "🎯 Цель"
        ]:

            state[user_id] = None

            await handle(update, context)

            return
        requests.post(API + "add/", json={
            "user_id": user_id,
            "name": text
        })

        await update.message.reply_text(f"Добавлено: {text}")
        state[user_id] = None

    elif user_state == "done":

        res = requests.post(API + "done/", json={
            "user_id": user_id,
            "name": text
        })

        result = res.json()

        if result["status"] == "already_done":

            await update.message.reply_text(
                "⚠️ Сегодня уже выполнено",
                reply_markup=markup
            )

        else:

            await update.message.reply_text(
                f"✅ Выполнено: {text}",
                reply_markup=markup
            )

        state[user_id] = None

    elif user_state == "delete":
        requests.post(API + "delete/", json={
            "user_id": user_id,
            "name": text
        })

        await update.message.reply_text(
            f"❌ Удалено: {text}",
            reply_markup=markup
        )

        state[user_id] = None

    else:
        await update.message.reply_text(
            "❌ Неизвестная команда"
        )
        
        
        


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, handle))

app.run_polling()