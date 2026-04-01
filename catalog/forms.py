from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['customer_name', 'customer_phone', 'event_date', 'guests_count']
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ваше имя'
            }),
            'customer_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+371 ХХ ХХХХХХ'
            }),
            'event_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'guests_count': forms.NumberInput(attrs={
                'class': 'form-control', 
                'min': '1', 
                'max': '500',
                'placeholder': 'Кол-во гостей'
            }),
        }