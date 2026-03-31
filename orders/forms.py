from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        # Берем только те поля, которые должен заполнять клиент
        fields = ['full_name', 'phone', 'address']
        
        # Делаем форму красивой для Bootstrap
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Иванов Иван'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': '+7 (777) 123-45-67'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3, 
                'placeholder': 'г. Астана, ул. Мангилик Ел...'
            }),
        }