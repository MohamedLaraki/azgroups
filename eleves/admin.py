from django.contrib import admin
from .models import Eleve

@admin.register(Eleve)
class EleveAdmin(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'groupe', 'telephone', 'actif')
    list_filter = ('groupe', 'actif')
    search_fields = ('nom', 'prenom', 'telephone')
