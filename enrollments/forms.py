from django import forms
from .models import Enrollments,Assignment,Submission

class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title','description','due_date']


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['file']

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollments
        fields = '__all__'
        widgets = {
            'enrolled_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'completed_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            
        }