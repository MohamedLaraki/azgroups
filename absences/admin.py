# absences/admin.py
from django.contrib import admin
from .models import Presence

@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('date', 'inscription', 'statut')
    list_filter = ('date', 'statut', 'inscription__groupe')
    search_fields = ('inscription__eleve__nom', 'inscription__eleve__prenom')
