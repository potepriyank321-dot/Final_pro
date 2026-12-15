from django.forms import ModelForm
from .models import Student


class stu_form(ModelForm):
    class Meta:
        model=Student
        fields='__all__'
        # fields=['fullname','email']