from django.urls import path
from .views import *

urlpatterns= [
    path('',add_task,name="add_task"),
    path('view_task/',view_task,name="view_task"),
    path("task/update/<int:pk>/", views.update_task, name="task-update"),
    path('delete_task/',delete_task,name="delete_task"),
]