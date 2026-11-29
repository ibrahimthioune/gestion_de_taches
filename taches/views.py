from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TacheForm
from .models import Tache


def creer_tache(request):
    """Crée une nouvelle tâche à partir du formulaire soumis."""
    if request.method == 'POST':
        form = TacheForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La tâche a été créée avec succès.')
            return redirect('taches:liste_taches')
    else:
        form = TacheForm()

    return render(request, 'taches/creer_tache.html', {'form': form})


def modifier_tache(request, pk):
    """Modifie une tâche existante."""
    tache = get_object_or_404(Tache, pk=pk)

    if request.method == 'POST':
        form = TacheForm(request.POST, instance=tache)
        if form.is_valid():
            form.save()
            messages.success(request, 'La tâche a été modifiée avec succès.')
            return redirect('taches:liste_taches')
    else:
        form = TacheForm(instance=tache)

    return render(request, 'taches/creer_tache.html', {
        'form': form,
        'tache': tache,
    })


def liste_taches(request):
    """Affiche toutes les tâches, de la plus récente à la plus ancienne."""
    taches = Tache.objects.all().order_by('-date_creation')
    return render(request, 'taches/liste_taches.html', {'taches': taches})


@require_POST
def supprimer_tache(request, pk):
    """Supprime une tâche existante."""
    tache = get_object_or_404(Tache, pk=pk)
    tache.delete()
    messages.success(request, 'La tâche a été supprimée avec succès.')
    return redirect('taches:liste_taches')
def detail_tache(request, pk):
    """Affiche les détails d'une tâche."""
    tache = get_object_or_404(Tache, pk=pk)
    return render(request, 'taches/detail_tache.html', {'tache': tache})