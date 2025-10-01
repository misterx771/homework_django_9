from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from django.http import HttpResponse
from datetime import datetime, timedelta

def all_todos(requests):
    data = Todo.objects.all()
    
    data = {
        "todo": data
    }
    
    return render(requests, "todo.html", context=data)

def create_todo(requests):
    data = requests.POST
    
    if requests.POST:
        title = requests.POST.get("title")
        desc = requests.POST.get("desc")
        date = requests.POST.get("date")
        time = requests.POST.get("time")
        status = requests.POST.get("status")

        date = datetime.strptime(date, "%Y-%m-%d")
        time = datetime.strptime(time, "%H:%M")
        
        date = date + timedelta(hours=time.hour, minutes=time.minute)
        
        Todo.objects.create(
            title = title,
            desc = desc,
            time = date,
            status = status
        )
    return redirect("/")

def delete_todo(requests, id):
    
    data = Todo.objects.filter(id=id)
    
    if data:
        data.delete()
        return redirect("/")
    else:
        return HttpResponse("Id hato kiritildi!")
    

def edit_todo(request, id):
    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":
        todo.title = request.POST.get("title")
        todo.desc = request.POST.get("desc")
        todo.time = request.POST.get("time")
        todo.status = request.POST.get("status")
        todo.save()
        return redirect("home")

    return render(request, "edit.html", {"todo": todo})


    