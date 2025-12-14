from django.urls import path
from . import views
from .views import (
    InscriptionListView, InscriptionCreateView,
    InscriptionUpdateView, InscriptionDeleteView,InscriptionsEnAttenteListView
)

app_name = 'inscriptions'

urlpatterns = [
    path('inscriptions/', InscriptionListView.as_view(), name='liste_inscriptions'),
    path('inscriptions/en-attente/', InscriptionsEnAttenteListView.as_view(), name='inscriptions_en_attente'),
    path('inscriptions/ajouter/', InscriptionCreateView.as_view(), name='ajouter_inscription'),
    path('inscriptions/<int:pk>/modifier/', InscriptionUpdateView.as_view(), name='modifier_inscription'),
    path('inscriptions/<int:pk>/supprimer/', InscriptionDeleteView.as_view(), name='supprimer_inscription'),
    path('export/excel/', views.export_inscriptions_excel, name='export_inscriptions_excel'),
    path('export/pdf/', views.export_inscriptions_pdf, name='export_inscriptions_pdf'),

]
