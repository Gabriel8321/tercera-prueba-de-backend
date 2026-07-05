from django import forms
from .models import Personajes

class PersonajesForm(forms.ModelForm):
    class Meta:
        model = Personajes
        fields = ['nombre', 'datos', 'publicado']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el nombre del personaje'
            }),
            'datos': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Escribe los datos aquí...'
            }),
            'publicado': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'nombre': 'nombre',
            'datos': 'datos',
            'publicado': '¿Publicar personaje?',
        }
