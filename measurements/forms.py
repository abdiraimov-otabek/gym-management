from django import forms
from .models import Measurements


class MeasurementForm(forms.ModelForm):
    class Meta:
        model = Measurements
        fields = [
            'height', 'weight', 'bicep', 'forearm', 'shoulder',
            'chest', 'waist', 'thigh', 'calf', 'bmi', 'date_recorded'
        ]
        widgets = {
            'height': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'bicep': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'forearm': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'shoulder': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'chest': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'waist': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'thigh': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'calf': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'bmi': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'date_recorded': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
