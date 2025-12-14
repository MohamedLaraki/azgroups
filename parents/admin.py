from django.contrib import admin
from .models import Parent

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'type_responsable', 'telephone1', 'email')
    search_fields = ('nom', 'prenom', 'telephone1', 'email')
    list_filter = ('type_responsable',)
