from django.shortcuts import render
from django.urls import *

def form(request):
    if request .method=='POST':
        fname=request.POST.get
        ('fname')
        print(fname)
        return render(request, "op.html", {"fname":fname})
    return render(request,"form.html")

def index(request):
    return render(request,"index.html")
