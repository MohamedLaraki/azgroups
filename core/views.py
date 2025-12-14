from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import User, Group
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib import messages

from .models import Niveau, Groupe, AnneeScolaire
from .forms import UserCreateForm, UserUpdateForm, PasswordResetForm
from core.decorators import group_required


@login_required
@group_required('Direction', 'Secrétariat')
def liste_niveaux(request):
    niveaux = Niveau.objects.all()
    return render(request, 'core/liste_niveaux.html', {'niveaux': niveaux})


@login_required
@group_required('Direction', 'Secrétariat')
def liste_groupes(request):
    groupes = Groupe.objects.select_related('niveau', 'annee_scolaire')
    return render(request, 'core/liste_groupes.html', {'groupes': groupes})


class NiveauListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Niveau
    template_name = 'core/liste_niveaux.html'
    context_object_name = 'niveaux'
    permission_required = 'core.view_niveau'

    def get_queryset(self):
        qs = Niveau.objects.all()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(nom__icontains=q)
        return qs


class NiveauCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Niveau
    fields = ['nom']
    template_name = 'core/niveau_form.html'
    success_url = reverse_lazy('core:liste_niveaux')
    permission_required = 'core.add_niveau'


class NiveauUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Niveau
    fields = ['nom']
    template_name = 'core/niveau_form.html'
    success_url = reverse_lazy('core:liste_niveaux')
    permission_required = 'core.change_niveau'


class NiveauDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Niveau
    template_name = 'core/niveau_confirm_delete.html'
    success_url = reverse_lazy('core:liste_niveaux')
    permission_required = 'core.delete_niveau'


class GroupeListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Groupe
    template_name = 'core/liste_groupes.html'
    context_object_name = 'groupes'
    permission_required = 'core.view_groupe'

    def get_queryset(self):
        qs = Groupe.objects.select_related('niveau', 'annee_scolaire')
        q = self.request.GET.get('q')
        niveau_id = self.request.GET.get('niveau')
        annee_id = self.request.GET.get('annee')

        if q:
            qs = qs.filter(Q(nom__icontains=q) | Q(niveau__nom__icontains=q))

        if niveau_id:
            qs = qs.filter(niveau_id=niveau_id)
        if annee_id:
            qs = qs.filter(annee_scolaire_id=annee_id)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['niveaux'] = Niveau.objects.all()
        context['annees'] = AnneeScolaire.objects.all()
        context['niveau_selected'] = self.request.GET.get('niveau', '')
        context['annee_selected'] = self.request.GET.get('annee', '')
        context['q'] = self.request.GET.get('q', '')
        return context


class GroupeCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Groupe
    fields = ['nom', 'niveau', 'annee_scolaire']
    template_name = 'core/groupe_form.html'
    success_url = reverse_lazy('core:liste_groupes')
    permission_required = 'core.add_groupe'


class GroupeUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Groupe
    fields = ['nom', 'niveau', 'annee_scolaire']
    template_name = 'core/groupe_form.html'
    success_url = reverse_lazy('core:liste_groupes')
    permission_required = 'core.change_groupe'


class GroupeDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Groupe
    template_name = 'core/groupe_confirm_delete.html'
    success_url = reverse_lazy('core:liste_groupes')
    permission_required = 'core.delete_groupe'


# ✅ STEP 1 FIX: Statut + Rôle filters now work
class UserListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = User
    template_name = 'core/liste_utilisateurs.html'
    context_object_name = 'users'
    permission_required = 'auth.view_user'
    paginate_by = 20  # optional

    def get_queryset(self):
        qs = User.objects.all().order_by('username')

        q = self.request.GET.get('q', '').strip()
        statut = self.request.GET.get('statut', '').strip()  # "1" / "0" / ""
        role = self.request.GET.get('role', '').strip()      # Group id

        # Search (username + email + names)
        if q:
            qs = qs.filter(
                Q(username__icontains=q) |
                Q(email__icontains=q) |
                Q(first_name__icontains=q) |
                Q(last_name__icontains=q)
            )

        # Statut: actif / inactif
        if statut == "1":
            qs = qs.filter(is_active=True)
        elif statut == "0":
            qs = qs.filter(is_active=False)

        # Rôle: Django Group
        if role and role.isdigit():
            qs = qs.filter(groups__id=int(role))

        return qs.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['q'] = self.request.GET.get('q', '')
        context['statut_selected'] = self.request.GET.get('statut', '')
        context['role_selected'] = self.request.GET.get('role', '')

        # for Role dropdown
        context['roles'] = Group.objects.all().order_by('name')

        return context


class UserCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = User
    form_class = UserCreateForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('core:liste_utilisateurs')
    permission_required = 'auth.add_user'


class UserUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'core/user_update_form.html'
    success_url = reverse_lazy('core:liste_utilisateurs')
    permission_required = 'auth.change_user'


@login_required
@permission_required('auth.change_user', raise_exception=True)
def toggle_user_active(request, pk):
    user = get_object_or_404(User, pk=pk)

    # Pour éviter de se désactiver soi-même par erreur :
    if user == request.user:
        messages.error(request, "Vous ne pouvez pas désactiver votre propre compte.")
        return redirect('core:liste_utilisateurs')

    user.is_active = not user.is_active
    user.save()
    messages.success(
        request,
        f"Compte de {user.username} {'activé' if user.is_active else 'désactivé'} avec succès."
    )
    return redirect('core:liste_utilisateurs')


@login_required
@permission_required('auth.change_user', raise_exception=True)
def reset_user_password(request, pk):
    user = get_object_or_404(User, pk=pk)

    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data["new_password1"]
            user.set_password(new_password)
            user.save()
            messages.success(request, f"Mot de passe de {user.username} réinitialisé.")
            return redirect('core:liste_utilisateurs')
    else:
        form = PasswordResetForm()

    return render(request, 'core/user_reset_password.html', {
        "form": form,
        "user_to_reset": user,
    })


@login_required
def supprimer_utilisateur(request, pk):
    user = get_object_or_404(User, pk=pk)

    # Sécurité : ne pas laisser supprimer son propre compte
    if user == request.user:
        messages.error(request, "Vous ne pouvez pas supprimer votre propre compte.")
        return redirect("core:liste_utilisateurs")

    user.delete()
    messages.success(request, "Utilisateur supprimé avec succès.")
    return redirect("core:liste_utilisateurs")
