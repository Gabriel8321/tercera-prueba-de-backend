from django.contrib import admin
from .models import Personajes

@admin.register(Personajes)
class PersonajeAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'autor', 'publicado', 'fecha_creacion']
    list_filter = ['publicado', 'autor']
    search_fields = ['titulo', 'contenido']
