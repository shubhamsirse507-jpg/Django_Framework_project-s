from django.http import HttpResponse
from django.shortcuts import render

def Home_page(request):
    return render(request,"Home_page.html")