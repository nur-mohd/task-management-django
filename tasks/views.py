from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm
from tasks.models import Employee, Task

# Create your views here.
def manager_dashboard(request):
   return render(request, "dashboard/manager-dashboard.html")

def user_dashboard(request):
    return render(request, "dashboard/user-dashboard.html")
 
def test(request):
    names = ["Nur", "Shakib", "Tamim"]
    count = 0
    for name in names:
        count += 1
    context = {
         "names": names,
        "age": 23,
        "count": count
    }
    return render(request, 'test.html', context)

def create_task(request):
    form = TaskModelForm() #For GET
    
    if request.method == 'POST':
        form = TaskModelForm(request.POST)
        if form.is_valid():
            
            '''For model form Data'''
            form.save()
            return render(request, 'task_form.html', {"form": form, "message": 'Task Added Successfully'})
            
    context = {"form": form}
    return render(request, "task_form.html", context)

def view_task(request):
    #retrive all data from task model
    tasks = Task.objects.all()
    
    #retrive a specific task
    task_3 = Task.objects.get(id=1)
    
    #Fetch The first task
    firstTask = Task.objects.first()
    return render(request, "show_task.html", {"tasks": tasks, "task3": task_3, "first_Task": firstTask})

   
    