from django.urls import path

from . import views

app_name = 'taches'

urlpatterns = [
    path('', views.creer_tache, name='creer_tache'),
    path('taches/', views.liste_taches, name='liste_taches'),
    path('taches/<int:pk>/', views.detail_tache, name='detail_tache'),
    path('taches/<int:pk>/modifier/', views.modifier_tache, name='modifier_tache'),
    path('taches/<int:pk>/supprimer/', views.supprimer_tache, name='supprimer_tache'),
]