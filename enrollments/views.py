from django.shortcuts import render,redirect,get_object_or_404
from .models import Enrollments
from .forms import EnrollmentForm

def enrollment_list(request):
    enrollments = Enrollments.objects.all()
    return render(request,"enrollments/enrollment_list.html",{"enrollments":enrollments})

def enrollment_add(request):
    form = EnrollmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("enrollment_list")
    return render(request,"enrollments/enrollment_add.html",{"form":form})

def enrollment_edit(request,pk):
    enrollment = get_object_or_404(Enrollments,pk=pk)
    form = EnrollmentForm(request.POST or None, instance=enrollment)
    if form.is_valid():
        form.save()
        return redirect("enrollment_list")
    return render(request,"enrollments/enrollment_edit.html",{"form":form})

def enrollment_delete(request,pk):
    enrollment = get_object_or_404(Enrollments,pk=pk)
    if request.method == 'POST':
        enrollment.delete()
        return redirect("enrollment_list")
    return render(request,"enrollments/enrollment_delete.html",{"enrollment":enrollment})