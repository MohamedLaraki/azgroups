from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView

from .models import Parent


class ParentListView(LoginRequiredMixin, ListView):
    model = Parent
    template_name = "parents/parent_list.html"
    context_object_name = "parents"
    paginate_by = 20


class ParentCreateView(LoginRequiredMixin, CreateView):
    model = Parent
    fields = [
        'civilite', 'nom', 'prenom', 'type_responsable',
        'telephone1', 'telephone2', 'email',
        'adresse', 'profession',
    ]
    template_name = "parents/parent_form.html"
    success_url = reverse_lazy("parents:list")


class ParentUpdateView(LoginRequiredMixin, UpdateView):
    model = Parent
    fields = [
        'civilite', 'nom', 'prenom', 'type_responsable',
        'telephone1', 'telephone2', 'email',
        'adresse', 'profession',
    ]
    template_name = "parents/parent_form.html"
    success_url = reverse_lazy("parents:list")


class ParentDeleteView(LoginRequiredMixin, DeleteView):
    model = Parent
    template_name = "parents/parent_confirm_delete.html"
    success_url = reverse_lazy("parents:list")


class ParentDetailView(LoginRequiredMixin, DetailView):
    model = Parent
    template_name = "parents/parent_detail.html"
    context_object_name = "parent"
