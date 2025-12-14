from django.contrib import admin
from .models import Enseignant, Affectation

@admin.register(Enseignant)
class EnseignantAdmin(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'matiere', 'telephone', 'actif')
    search_fields = ('nom', 'prenom', 'matiere')

@admin.register(Affectation)
class AffectationAdmin(admin.ModelAdmin):
    list_display = ('enseignant', 'groupe')
    list_filter = ('groupe',)
