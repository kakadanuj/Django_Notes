from django import forms

from intern_app.models import Intern


class InternForm(forms.ModelForm):
    class Meta:
        model = Intern
        fields = ['name', 'email', 'phone', 'department', 'start_date', 'end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }
