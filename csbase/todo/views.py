from django.shortcuts import render, redirect
from django.http import HttpResponse
from todo.models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
import logging
from todo.fetchdb import fetchdb

logger = logging.getLogger('django')

def defaultView(request):
    if request.user.is_anonymous:
        return redirect('/accounts/login/')
    else:
        return redirect(f'/{request.user}')

# @login_required
# def indexView(request):
#     return render(request, 'todo/index.html', context={"tasks" : list(Task.objects.filter(user=request.user))})

def indexView(request, username):
    conn = fetchdb()
    list = conn.cursor().execute("SELECT task FROM Tasks WHERE user=\'" + username + "\'").fetchall()
    tasklist = []
    for l in list:
        tasklist.append(l[0])
    return render(request, 'todo/index.html', context={"tasks" : tasklist, "name" : username})
  
# def addView(request):
#     if request.method == 'POST':
#         print(request.POST.get('addedtask'))
#         task = Task(user=request.user, task=request.POST.get('addedtask'))
#         task.save()
#         t = task=request.POST.get('addedtask')
#         u = task=request.user
#         logger.info(f'Added note: {t} by {u}')
#     return redirect('/')

def addView(request, username):
    if request.method == 'POST':

        conn = fetchdb()
        conn.cursor().executescript("INSERT INTO Tasks (user, task) VALUES(\'" + username + "\', \'" + request.POST.get('addedtask') + "\')")
        conn.commit()
        t = request.POST.get('addedtask')
        logger.info(f'Added note: {t} by {username}')
    return redirect('/')

# def deleteView(request):
#     tasks = Task.objects.filter(user=request.user, task=request.POST.get('text'))
#     for task in tasks:
#         task.delete()
#         t = task.task
#         u = task.user
#         logger.info(f'Deleted note: {t} by {u}')
#     return redirect('/')

def deleteView(request, username):
    #tasks = Task.objects.filter(user=User.objects.get(username=username), task=request.POST.get('text'))
    task = request.POST.get('text')
    logger.info(f'Deleted note: {task} by {username}')
    conn = fetchdb()
    conn.cursor().execute("DELETE FROM Tasks WHERE user=\'" + username + "\' and task=\'" + task + "\'")
    conn.commit()

    return redirect('/')