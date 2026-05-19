from django.urls import path
from .views import *

urlpatterns = [
    path("", habits_list),
    path("add/", add_habit),
    path("done/", done_habit),
    path("delete/", delete_habit),
]