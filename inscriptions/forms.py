from django import forms
from .models import Inscription
from core.models import Niveau


class InscriptionCreateForm(forms.ModelForm):
    # Champs Élève que tu veux saisir dans l’inscription
    eleve_nom = forms.CharField(label="Nom de l'élève")
    eleve_prenom = forms.CharField(label="Prénom de l'élève")

    class Meta:
        model = Inscription
        fields = [
            'groupe',
            'annee_scolaire',
            'niveau_demande',
            'dernier_etablissement',
            'tuteur_nom_prenom',
            'telephone_contact',
            'description',
            'statut',
            'frais_scolarite',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
