from django.shortcuts import render,redirect
from .models import Course,Category,Tag
from .forms import CourseForm,CategoryForm,TagForm

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_add(request):
    form = CourseForm(request.POST or None,request.FILES)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'courses/course_add.html', {'form': form})

def course_edit(request,pk):
    course = Course.objects.filter(pk=pk).first()
    form = CourseForm(request.POST or None,instance=course)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'courses/course_edit.html', {'form': form})

def course_delete(request,pk):
    course = Course.objects.filter(pk=pk).first()
    if request.method == 'POST':
        course.delete()
        return redirect('course_list')
    return render(request, 'courses/course_delete.html', {'course': course})

# category
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'categories/category_list.html', {'categories': categories})

def category_add(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'categories/category_add.html', {'form': form})

def category_edit(request, pk):
    category = Category.objects.filter(pk=pk).first()
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'categories/category_edit.html', {'form': form})

def category_delete(request, pk):
    category = Category.objects.filter(pk=pk).first()
    if request.method == 'POST':
        category.delete()
        return redirect('category_list')
    return render(request, 'categories/category_delete.html', {'category': category})

# tags
def tag_list(request):
    tags = Tag.objects.all()
    return render(request, 'tags/tag_list.html', {'tags': tags})

def tag_add(request):
    form = TagForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('tag_list')
    return render(request, 'tags/tag_add.html', {'form': form})

def tag_edit(request, pk):
    tag = Tag.objects.filter(pk=pk).first()
    form = TagForm(request.POST or None, instance=tag)
    if form.is_valid():
        form.save()
        return redirect('tag_list')
    return render(request, 'tags/tag_edit.html', {'form': form})

def tag_delete(request, pk):
    tag = Tag.objects.filter(pk=pk).first()
    if request.method == 'POST':
        tag.delete()
        return redirect('tag_list')
    return render(request, 'tags/tag_delete.html', {"tag":tag})
