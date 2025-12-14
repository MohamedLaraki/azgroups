from django.contrib import admin
from .models import AnneeScolaire, Niveau, Groupe

@admin.register(AnneeScolaire)
class AnneeScolaireAdmin(admin.ModelAdmin):
    list_display = ('annee_debut', 'annee_fin', 'actif')
    list_filter = ('actif',)

@admin.register(Niveau)
class NiveauAdmin(admin.ModelAdmin):
    list_display = ('nom',)

@admin.register(Groupe)
class GroupeAdmin(admin.ModelAdmin):
    list_display = ('nom', 'niveau', 'annee_scolaire')
    list_filter = ('niveau', 'annee_scolaire')
