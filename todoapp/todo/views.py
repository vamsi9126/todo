from django.shortcuts import render, redirect ,get_object_or_404
from django.urls import reverse
from .models import Task


def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'todo/tasks_list.html', {'tasks': tasks})

def task_completed_list(request):
    tasks = Task.objects.all().order_by().filter(completed=True)
    return render(request, 'todo/task_completed_list.html', {'tasks':tasks})

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        if title:
            Task.objects.create(title=title, description=description)
            return redirect(reverse('todo:task_list'))
    return render(request, 'todo/task_form.html')

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title', '')
        description = request.POST.get('description', '')
        confirmation = request.POST.get('confirmation', 'no')
        task.title = title
        task.description = description
        task.completed = (confirmation == 'yes')
        task.save()
        return redirect(reverse('todo:task_list'))
    return render(request, 'todo/task_form.html', {'task': task})

def task_delete(request, pk):
    task=get_object_or_404(Task, pk=pk)
    if request.method=='POST':
        task.delete()
        return redirect(reverse('todo:task_list'))
    return render(request, 'todo/task_confirm_delete.html', {'task': task})

def task_toggle(request, pk):
    ctask = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        ctask.completed = True if not ctask.completed else False
        ctask.save()
        if ctask.completed:
            return redirect(reverse('todo:task_completed_list'))
        else:
            return redirect(reverse('todo:task_list'))
    return redirect(reverse('todo:task_list'))