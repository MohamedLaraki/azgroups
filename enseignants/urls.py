from django.urls import path
from .views import (
    EnseignantListView, EnseignantCreateView,
    EnseignantUpdateView, EnseignantDeleteView
)

app_name = 'enseignants'

urlpatterns = [
    path('enseignants/', EnseignantListView.as_view(), name='liste_enseignants'),
    path('enseignants/ajouter/', EnseignantCreateView.as_view(), name='ajouter_enseignant'),
    path('enseignants/<int:pk>/modifier/', EnseignantUpdateView.as_view(), name='modifier_enseignant'),
    path('enseignants/<int:pk>/supprimer/', EnseignantDeleteView.as_view(), name='supprimer_enseignant'),
]
