from django.db import models


class Habit(models.Model):
    user_id = models.IntegerField()
    name = models.CharField(max_length=100)
    count = models.IntegerField(default=0)
    last_done = models.DateField(null=True, blank=True)