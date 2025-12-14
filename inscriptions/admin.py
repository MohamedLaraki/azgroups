from django.contrib import admin
from .models import Inscription

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'groupe', 'annee_scolaire', 'statut', 'frais_scolarite', 'montant_paye', 'reste_a_payer')
    list_filter = ('statut', 'annee_scolaire', 'groupe')
    search_fields = ('eleve__nom', 'eleve__prenom')
