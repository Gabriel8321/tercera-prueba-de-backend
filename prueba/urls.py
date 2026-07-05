from django.urls import path
from . import views

urlpatterns = [
    # LIST
    path('', views.lista_personajes, name='lista_personajes'),
    # DETAIL
    path('personaje/<int:pk>/', views.detalle_personaje, name='detalle_personaje'),
    # CREATE
    path('personaje/nuevo/', views.crear_personaje, name='crear_personaje'),
    # UPDATE
    path('personaje/<int:pk>/editar/', views.editar_personaje, name='editar_personaje'),
    # DELETE
    path('personaje/<int:pk>/eliminar/', views.eliminar_personaje, name='eliminar_personaje'),
]
