from django.shortcuts import render
from todo.models import details
# Create your views here.
def add_task(request):
    if request.method=='POST':
        ip=request.POST.get("task_name")
        details.objects.create(taskname=ip)
        print("data inserted")
    return render(request,"todo/home.html")


def view_task(request):
    data=details.objects.all()
    return render(request,"todo/view_task.html",{"data":data})

from django.shortcuts import render, get_object_or_404, redirect
from .models import Task

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task_name = request.POST.get("task_name", "").strip()
        if task_name:
            task.task_name = task_name
            task.save()
            return redirect("task-list")  # or your actual task list URL name

    return render(request, "todo/update_task.html", {"task": task})

def delete_task(request):
    data=details.objects.all()
    return render(request,"todo/view_task.html/delete_task.html",{"data":data})