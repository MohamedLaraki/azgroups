# absences/urls.py

from django.urls import path
from .views import marquer_presence, AbsenceListView

app_name = 'absences'

urlpatterns = [
    path('marquer/', marquer_presence, name='marquer_presence'),
    path('liste/', AbsenceListView.as_view(), name='liste_absences'),
]
