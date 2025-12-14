from django.urls import path
from . import views

app_name = "parents"

urlpatterns = [
    path('', views.ParentListView.as_view(), name='list'),
    path('liste/', views.ParentListView.as_view(), name='liste_parents'),
    path('ajouter/', views.ParentCreateView.as_view(), name='create'),
    path('<int:pk>/modifier/', views.ParentUpdateView.as_view(), name='update'),
    path('<int:pk>/supprimer/', views.ParentDeleteView.as_view(), name='delete'),
    path('<int:pk>/', views.ParentDetailView.as_view(), name='detail'),
]
