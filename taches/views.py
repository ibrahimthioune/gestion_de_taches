from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import TacheForm


def creer_tache(request):
    """Crée une nouvelle tâche à partir du formulaire soumis."""
    if request.method == 'POST':
        form = TacheForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La tâche a été créée avec succès.')
            return redirect('taches:creer_tache')
    else:
        form = TacheForm()

    return render(request, 'taches/creer_tache.html', {'form': form})
