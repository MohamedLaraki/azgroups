from django.urls import path
from . import views
from .views import (
    EleveListView, EleveCreateView,
    EleveUpdateView, EleveDeleteView , EleveDetailView
)

app_name = 'eleves'

urlpatterns = [
    path('eleves/', EleveListView.as_view(), name='liste_eleves'),
    path('eleves/ajouter/', EleveCreateView.as_view(), name='ajouter_eleve'),
    path('eleves/<int:pk>/', EleveDetailView.as_view(), name='detail_eleve'),
    path('eleves/<int:pk>/modifier/', EleveUpdateView.as_view(), name='modifier_eleve'),
    path('eleves/<int:pk>/supprimer/', EleveDeleteView.as_view(), name='supprimer_eleve'),
    path("export/excel/", views.export_eleves_excel, name="export_eleves_excel"),
    path("export/pdf/", views.export_eleves_pdf, name="export_eleves_pdf"),
]
