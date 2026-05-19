# 🤖 HabitChatBot

### Telegram chatbot for habit tracking and daily productivity

HabitChatBot is a Telegram bot created using Python, Django, and SQLite database.

The project allows users to manage daily habits, track personal progress, complete goals, and monitor activity directly inside Telegram.

The chatbot communicates with Django backend API and stores all user data in SQLite database.

---

# 📌 Project Description

The main purpose of the project is to help users improve self-discipline and build useful habits.

The bot supports:

- adding habits;
- deleting habits;
- completing habits;
- displaying habit lists;
- viewing statistics;
- goal tracking;
- profile information;
- help menu.

The project was developed as a habit management system with Telegram interface and Django backend.

---

# 🛠 Technologies Used

- Python
- Django
- Telegram Bot API
- SQLite3
- Requests
- JSON

---

# ⚙️ Installation Guide

Install all required libraries:

```bash
pip install django python-telegram-bot requests
```

---

# ▶️ Launch Instructions

### Start Django backend

```bash
cd backend
python manage.py runserver
```

### Start Telegram bot

```bash
python bot.py
```

---

# 💬 Examples of Bot Usage

## ➕ Add Habit

User presses button:

```text
➕ Добавить
```

Bot asks user to enter habit name and saves it into database.

---

## ✅ Complete Habit

User presses button:

```text
✅ Выполнено
```

Bot displays habit list and marks selected habit as completed.

The system prevents multiple completions during one day.

---

## ❌ Delete Habit

User presses button:

```text
❌ Удалить
```

Bot displays all habits and removes selected habit from database.

---

## 📋 Show Habits

User presses button:

```text
📋 Показать
```

Bot displays all habits with completion statistics.

Example:

```text
Workout — 5 days
Reading — 3 days
Drink Water — 7 days
```

---

## 📊 Statistics

Displays:

- total habits;
- completed habits;
- best habit progress.

---

## 👤 Profile

Displays:

- user ID;
- total habits;
- user progress information.

---

## 🎯 Goal

Displays habit goal progress and completion percentage.

---

## ℹ️ Help

Displays all available commands and bot functions.

---

# 📸 Interface Screenshots

## Main Menu

![Main Menu](screenshots/bot.png)

## Adding Habit

![Add Habit](screenshots/add.png)

## Deleting Habit

![Delete Habit](screenshots/delete.png)

## Goal Progress

![Goal](screenshots/goal.png)

## User Profile

![Profile](screenshots/profile.png)

## Habit Selection

![Selection](screenshots/select.png)

## Statistics

![Statistics](screenshots/stats.png)

---

# 👨‍💻 Author

Askhat Zhanbolatuly
