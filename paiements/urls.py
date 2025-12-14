from django.urls import path
from . import views
from .views import (
    PaiementListView, PaiementCreateView,
    PaiementUpdateView, PaiementDeleteView,ImpayesListView,
)

app_name = 'paiements'

urlpatterns = [
    path('paiements/', PaiementListView.as_view(), name='liste_paiements'),
    path('paiements/impayes/', ImpayesListView.as_view(), name='liste_impayes'),
    path('paiements/ajouter/', PaiementCreateView.as_view(), name='ajouter_paiement'),
    path('paiements/<int:pk>/modifier/', PaiementUpdateView.as_view(), name='modifier_paiement'),
    path('paiements/<int:pk>/supprimer/', PaiementDeleteView.as_view(), name='supprimer_paiement'),
    path('export/excel/', views.export_paiements_excel, name='export_paiements_excel'),
    path('export/pdf/', views.export_paiements_pdf, name='export_paiements_pdf'),
]
