from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Asha Raman", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"placeholder": "name@example.edu", "autocomplete": "email"}),
        }
