from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from .models import Enseignant, Affectation
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db import models


@login_required
def liste_enseignants(request):
    enseignants = Enseignant.objects.all()
    affectations = Affectation.objects.select_related('enseignant', 'groupe', 'groupe__niveau')
    # on peut afficher les groupes par enseignant plus tard
    return render(request, 'enseignants/liste_enseignants.html', {
        'enseignants': enseignants,
        'affectations': affectations,
    })


class EnseignantListView(LoginRequiredMixin,PermissionRequiredMixin, ListView):
    model = Enseignant
    template_name = 'enseignants/liste_enseignants.html'
    context_object_name = 'enseignants'
    permission_required = 'enseignants.view_enseignant'

    def get_queryset(self):
        qs = Enseignant.objects.all()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(
                models.Q(nom__icontains=q) |
                models.Q(prenom__icontains=q) |
                models.Q(matiere__icontains=q)
            )
        return qs

class EnseignantCreateView(LoginRequiredMixin,PermissionRequiredMixin, CreateView):
    model = Enseignant
    fields = ['nom', 'prenom', 'matiere', 'email', 'telephone', 'actif']
    template_name = 'enseignants/enseignant_form.html'
    success_url = reverse_lazy('enseignants:liste_enseignants')
    permission_required = 'enseignants.add_enseignant'
    

class EnseignantUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = Enseignant
    fields = ['nom', 'prenom', 'matiere', 'email', 'telephone', 'actif']
    template_name = 'enseignants/enseignant_form.html'
    success_url = reverse_lazy('enseignants:liste_enseignants')
    permission_required = 'enseignants.change_enseignant'

class EnseignantDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Enseignant
    template_name = 'enseignants/enseignant_confirm_delete.html'
    success_url = reverse_lazy('enseignants:liste_enseignants')
    permission_required = 'enseignants.delete_enseignant'
