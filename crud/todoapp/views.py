from django.shortcuts import render,redirect
from .models import Task

def home(request):
    tasks=list(Task.objects.all())
    return render(request,"home.html",{"tasks":tasks})

def add(request):
    if request.method=='POST':
        t=request.POST.get('title')
        d=request.POST.get('description')
        st=request.POST.get('starttime')
        ft=request.POST.get('finishtime')
        dt=request.POST.get('date')
        Task.objects.create(title=t,description=d,starttime=st,finishtime=ft,date=dt)
        return redirect('home')
    
def delete(request,id):
    tasks=Task.objects.get(id=id)
    tasks.delete()
    return redirect('home')

def update(request,id):
    tasks=Task.objects.get(id=id)
    if request.method=='POST':
        tasks.title=request.POST.get('title')
        tasks.description=request.POST.get('description')
        tasks.starttime=request.POST.get('starttime')
        tasks.finishtime=request.POST.get('finishtime')
        tasks.date=request.POST.get('date')
        tasks.save()
        return redirect('home')
    return render(request,'update.html',{'tasks':tasks})

