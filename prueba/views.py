from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Personajes 
from .forms import PersonajesForm

# ── LIST: Ver todos los Personajes ────────────────────────────────────────────
def lista_personajes(request):
    """Página pública: muestra personajes publicados. 
       Si el usuario está autenticado, también ve los suyos sin publicar."""
    if request.user.is_authenticated:
        personaje = Personajes.objects.filter(autor=request.user)
    else:
        personaje = Personajes.objects.filter(publicado=True)
    return render(request, 'prueba/lista.html', {'personajes': personaje})

# ── DETAIL: Ver un personaje ────────────────────────────────────────────────
def detalle_personaje(request, pk):
    personaje = get_object_or_404(Personajes, pk=pk)
    # Solo el autor puede ver sus artículos no publicados
    if not personaje.publicado and personaje.autor != request.user:
        messages.error(request, 'Este personaje no está disponible.')
        return redirect('lista_personajes')
    return render(request, 'prueba/detalle.html', {'personaje': personaje})

# ── CREATE: Crear personaje ────────────────────────────────────────────────
@login_required  # solo usuarios autenticados pueden crear
def crear_personaje(request):
    if request.method == 'POST':
        form = PersonajesForm(request.POST)
        if form.is_valid():
            personaje = form.save(commit=False)  # no guarda aún en BD
            personaje.autor = request.user       # asigna el usuario actual
            personaje.save()
            messages.success(request, '¡Personaje creado exitosamente!')
            return redirect('detalle_personaje', pk=personaje.pk)
    else:
        form = PersonajesForm()
    return render(request, 'prueba/form.html', {'form': form, 'accion': 'Crear'})
# ── UPDATE: Editar personaje ────────────────────────────────────────────────
@login_required
def editar_personaje(request, pk):
    personaje = get_object_or_404(Personajes, pk=pk, autor=request.user)  # solo el autor puede editar
    if request.method == 'POST':
        form = PersonajesForm(request.POST, instance=personaje)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Personaje actualizado!')
            return redirect('detalle_personaje', pk=personaje.pk)
    else:
        form = PersonajesForm(instance=personaje)
    return render(request, 'prueba/form.html', {'form': form, 'accion': 'Editar', 'personaje': personaje})

# ── DELETE: Eliminar personaje ──────────────────────────────────────────────
@login_required
def eliminar_personaje(request, pk):
    personaje = get_object_or_404(Personajes, pk=pk, autor=request.user)
    if request.method == 'POST':
        personaje.delete()
        messages.success(request, 'Personaje eliminado.')
        return redirect('lista_personajes')
    return render(request, 'prueba/eliminar.html', {'personaje': personaje})