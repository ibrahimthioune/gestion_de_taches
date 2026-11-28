from django.contrib import messages
from django.shortcuts import redirect, render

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


def liste_taches(request):
    """Affiche toutes les tâches, de la plus récente à la plus ancienne."""
    taches = Tache.objects.all().order_by('-date_creation')
    return render(request, 'taches/liste_taches.html', {'taches': taches})
