from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Panel de administración
    path('admin/', admin.site.urls),

    # Autenticación nativa de Django (login / logout)
    path('accounts/login/', auth_views.LoginView.as_view(template_name='prueba/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='lista_personajes'), name='logout'),

    # App prueba en la raíz
    path('', include('prueba.urls')),
]

