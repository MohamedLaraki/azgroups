from django.urls import path
from . import views
from .views import (
    NiveauListView, NiveauCreateView, NiveauUpdateView, NiveauDeleteView,
    GroupeListView, GroupeCreateView, GroupeUpdateView, GroupeDeleteView
)

app_name = 'core'

urlpatterns = [
    path('niveaux/', NiveauListView.as_view(), name='liste_niveaux'),
    path('niveaux/ajouter/', NiveauCreateView.as_view(), name='ajouter_niveau'),
    path('niveaux/<int:pk>/modifier/', NiveauUpdateView.as_view(), name='modifier_niveau'),
    path('niveaux/<int:pk>/supprimer/', NiveauDeleteView.as_view(), name='supprimer_niveau'),

    
    path('groupes/', GroupeListView.as_view(), name='liste_groupes'),
    path('groupes/ajouter/', GroupeCreateView.as_view(), name='ajouter_groupe'),
    path('groupes/<int:pk>/modifier/', GroupeUpdateView.as_view(), name='modifier_groupe'),
    path('groupes/<int:pk>/supprimer/', GroupeDeleteView.as_view(), name='supprimer_groupe'),
    
    path('utilisateurs/', views.UserListView.as_view(), name='liste_utilisateurs'),
    path('utilisateurs/ajouter/', views.UserCreateView.as_view(), name='ajouter_utilisateur'),
    path('utilisateurs/<int:pk>/modifier/', views.UserUpdateView.as_view(), name='modifier_utilisateur'),
    path('utilisateurs/<int:pk>/toggle-active/', views.toggle_user_active, name='toggle_utilisateur'),
    path('utilisateurs/<int:pk>/reset-password/', views.reset_user_password, name='reset_mot_de_passe_utilisateur'),
    path("utilisateurs/<int:pk>/supprimer/",views.supprimer_utilisateur,name="supprimer_utilisateur",),
]


