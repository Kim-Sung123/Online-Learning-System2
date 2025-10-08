from django import forms
from .models import Instructor

class InstructorsForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = ['name', 'phone', 'date_of_birth','address','salary']

    