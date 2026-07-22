from django.shortcuts import render

def Home_page(request):
    return render(request, 'Home_page.html')

def kolhapur(request):
    return render(request, 'kolhapur.html')

def nagpur(request):
    return render(request, 'nagpur.html')

def pune(request):
    return render(request, 'pune.html')