from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about_us(request):
    return render(request, 'about_us.html')

def training(request):
    return render(request, 'training.html')

def courses(request):
    return render(request, 'courses.html')

def contact_us(request):
    return render(request, 'contact_us.html')
