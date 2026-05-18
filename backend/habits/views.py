from django.shortcuts import render

from django.http import JsonResponse
from .models import Habit
import json

from django.http import HttpResponse

def home(request):
    html = """
    <h1>Habit Chat-Bot</h1>
    <p>Telegram бот для отслеживания привычек</p>

    <h3>Функции:</h3>
    <ul>
        <li>Добавление привычек</li>
        <li>Удаление привычек</li>
        <li>Отметка выполнения</li>
        <li>Просмотр списка привычек</li>
    </ul>

    <p>Python + Django + Telegram Bot API</p>
    """

    return HttpResponse(html)
def get_habits(request):
    user_id = request.GET.get("user_id")
    habits = Habit.objects.filter(user_id=user_id)
    return JsonResponse(list(habits.values()), safe=False)

def add_habit(request):
    data = json.loads(request.body)

    Habit.objects.create(
        user_id=data["user_id"],
        name=data["name"]
    )

    return JsonResponse({"ok": True})

def done_habit(request):
    data = json.loads(request.body)

    habit = Habit.objects.get(
        user_id=data["user_id"],
        name=data["name"]
    )

    habit.count += 1
    habit.save()

    return JsonResponse({"ok": True})

def delete_habit(request):
    data = json.loads(request.body)

    Habit.objects.filter(
        user_id=data["user_id"],
        name=data["name"]
    ).delete()

    return JsonResponse({"ok": True})
