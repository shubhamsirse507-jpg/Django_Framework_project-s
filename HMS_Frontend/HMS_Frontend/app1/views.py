from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def welcome_app(request):
    return HttpResponse("<h1>welcome app1</h1>")

def welcome2(request):
    return HttpResponse("<h1>view connecting to same app url </h1>")

def home(request):
    return render(request,"app1/home.html")