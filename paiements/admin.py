from django.contrib import admin
from .models import Paiement

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('inscription', 'date_paiement', 'montant', 'mode_paiement')
    list_filter = ('date_paiement', 'mode_paiement')
    search_fields = ('inscription__eleve__nom', 'inscription__eleve__prenom', 'reference')
