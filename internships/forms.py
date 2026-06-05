from django import forms
from .models import Internship


class InternshipForm(forms.ModelForm):

    class Meta:
        model = Internship

        fields = [
            'title',
            'category',
            'location',
            'description',
            'requirements',
            'deadline'
        ]

        widgets = {
            'deadline': forms.DateInput(
                attrs={'type': 'date'}
            )
        }