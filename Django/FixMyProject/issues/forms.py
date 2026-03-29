from django import forms
from .models import Issue


class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['title', 'description', 'location', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'input-field', 'placeholder': 'Issue summary'}),
            'description': forms.Textarea(attrs={'class': 'input-field', 'placeholder': 'Describe the issue clearly...', 'rows': 5}),
            'location': forms.TextInput(attrs={'class': 'input-field', 'placeholder': 'Street name, town or landmark'}),
            'category': forms.Select(attrs={'class': 'input-field'}),
        }
