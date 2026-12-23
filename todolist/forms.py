
from django import forms
from todolist.models import Task


class Taskform(forms.ModelForm):

    class Meta:
        model = Task

        fields = ["task"]

        labels = {
            "task": "Task name"
        }

        widgets = {
            "task": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "What do you need to do?",
                "autocomplete": "off"
            })
        }
