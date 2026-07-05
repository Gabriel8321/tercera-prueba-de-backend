from django.db import models
from django.contrib.auth.models import User  # ← tabla users que trae Django

class Personajes(models.Model):
    autor = models.ForeignKey(User,
        on_delete = models.CASCADE,   # si se borra el usuario, se borran sus artículos
        related_name = 'Personajes'
    )
    nombre = models.CharField(max_length=250)
    datos = models.TextField()
    
    publicado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)  # se llena automáticamente
    fecha_actualizacion = models.DateTimeField(auto_now=True) # se actualiza automáticamente

    def __str__(self):
        return self.nombre

    class Meta:
        ordering = ['-fecha_creacion']  # más recientes primero
        verbose_name = 'Personaje'
        verbose_name_plural = 'Personajes'

