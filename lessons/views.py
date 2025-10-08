from django.shortcuts import render,redirect
from .models import Lessons
from .forms import LessonForm

def lesson_list(request):
    lessons = Lessons.objects.all()
    return render(request, 'lessons/lesson_list.html', {'lessons': lessons})

def lesson_add(request):
    form = LessonForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("lesson_list")
    return render (request,"lessons/lesson_add.html",{"form":form})

def lesson_edit(request,pk):
    lesson = Lessons.objects.filter(pk=pk).first()
    form = LessonForm(request.POST or None,instance=lesson)
    if form.is_valid():
        form.save()
        return redirect("lesson_list")
    return render (request,"lessons/lesson_edit.html",{"form":form})

def lesson_delete(request,pk):
    lesson = Lessons.objects.filter(pk=pk).first()
    if request.method == 'POST':
        lesson.delete()
        return redirect("lesson_list")
    return render (request,"lessons/lesson_delete.html",{"lesson":lesson})
    