from django.http import HttpResponse
from django.shortcuts import render

def welcome(request):
    return HttpResponse("<u>welcome Coder's to django world!</u>")