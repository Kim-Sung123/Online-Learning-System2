from django import forms
from .models import Course,Tag,Category

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name','description']
        
class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = '__all__'
        
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'
        widgets = {
            'published_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'start_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }