HabitChatBot

1. Project Name
   HabitChatBot — Telegram chatbot for tracking daily habits and personal progress.

2. Project Description

HabitChatBot is a Telegram bot developed using Python, Django, and SQLite database.

The main goal of the project is to help users manage useful habits, monitor daily activity, and improve self-discipline.

The chatbot works directly inside Telegram and allows users to interact with the system through buttons and commands.

The project includes:

Telegram user interface
Django backend API
SQLite database
Habit tracking system
Statistics system
Goal progress tracking
User profile system

The chatbot processes user requests, stores data in database, and responds to different commands.

3. Technologies Used
   Python
   Django
   Telegram Bot API
   SQLite3
   Requests
   JSON

4. Installation Guide
   Install required libraries:

pip install django python-telegram-bot requests

5. Launch Instructions

Start Django backend:
cd backend
python manage.py runserver

Start Telegram bot:
python bot.py

6. Examples of Bot Usage
   ➕ Add Habit

Button:
➕ Добавить

Function:

adds a new habit to database.

Example:
Drink Water

✅ Complete Habit

Button:
✅ Выполнено

Function:

marks habit as completed;
increases completion counter;
prevents multiple completions in one day.
❌ Delete Habit

Button:
❌ Удалить

Function:

removes selected habit from database.
📋 Show Habits

Button:
📋 Показать

Function:

displays all user habits;
shows completion count for every habit.

Example:

Drink Water — 5 days
Workout — 3 days

📊 Statistics

Button:
📊 Статистика

Function:

displays total habits;
displays total completed actions;
shows best habit.
👤 Profile

Button:
👤 Профиль

Function:

displays user ID;
shows total habits;
shows total completed actions.
🎯 Goal

Button:
🎯 Цель

Function:

tracks progress toward user goal;
displays completion percentage.
ℹ️ Help

Button:
ℹ️ Помощь

Function:
displays all available bot commands and features.

7. Screenshots

## Screenshots

### Main Menu

![Main Menu](screenshots/bot.png)

### Add Habit

![Add Habit](screenshots/add.png)

### Delete Habit

![Delete Habit](screenshots/delete.png)

### Goal Progress

![Goal](screenshots/goal.png)

### Profile

![Profile](screenshots/profile.png)

### Habit Selection

![Selection](screenshots/select.png)

### Statistics

![Statistics](screenshots/stats.png)
