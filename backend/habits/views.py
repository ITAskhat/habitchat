from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Habit
import json
from datetime import date


def habits_list(request):

    user_id = request.GET.get("user_id")

    habits = Habit.objects.filter(user_id=user_id)

    data = []

    for h in habits:
        data.append({
            "name": h.name,
            "count": h.count
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def add_habit(request):

    data = json.loads(request.body)

    Habit.objects.create(
        user_id=data["user_id"],
        name=data["name"],
        count=0
    )

    return JsonResponse({"status": "ok"})


@csrf_exempt
def done_habit(request):

    data = json.loads(request.body)

    habit = Habit.objects.get(
        user_id=data["user_id"],
        name=data["name"]
    )

    today = date.today()

    if habit.last_done != today:

        habit.count += 1
        habit.last_done = today
        habit.save()

        return JsonResponse({
            "status": "success"
        })

    return JsonResponse({
        "status": "already_done"
    })


@csrf_exempt
def delete_habit(request):

    data = json.loads(request.body)

    Habit.objects.filter(
        user_id=data["user_id"],
        name=data["name"]
    ).delete()

    return JsonResponse({"status": "ok"})