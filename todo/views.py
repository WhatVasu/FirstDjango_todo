from django.shortcuts import redirect, render
from .models import Task
# Create your views here.
def home(request):
  tasks=Task.objects.filter(is_completed=False)
  context={'untasks':tasks}
  completed_tasks=Task.objects.filter(is_completed=True)
  context['ctasks']=completed_tasks
  return render(request, 'home.html',context)

def add_task(request):
  desc=request.POST.get('description')
  task=Task(description=desc)
  task.save()
  return redirect('home')

def delete_task(request, id):
  t=Task.objects.get(id=id)
  t.delete()
  return redirect('home')

def mark_completed(request, id):
  t=Task.objects.get(id=id)
  t.is_completed=True
  t.save()
  return redirect('home')