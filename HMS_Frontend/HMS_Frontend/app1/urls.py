from django.urls import path
from .views import *

urlpatterns = [
    path('welcome2/',welcome2,name="welcome2"),
    path('home/',home,name="home")
]