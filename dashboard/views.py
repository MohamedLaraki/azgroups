from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from django.db.models import Sum, Count
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from eleves.models import Eleve
from core.models import Groupe, Niveau, AnneeScolaire
from inscriptions.models import Inscription
from paiements.models import Paiement
from django.views.generic import TemplateView


class DashboardView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'
    permission_required = 'dashboard.view_dashboard'
@login_required

def index(request):
    # Année scolaire active
    annee_active = AnneeScolaire.objects.filter(actif=True).first()

    inscriptions = Inscription.objects.select_related(
        'eleve', 'groupe', 'groupe__niveau', 'annee_scolaire'
    )
    paiements = Paiement.objects.select_related('inscription', 'inscription__eleve')

    if annee_active:
        inscriptions = inscriptions.filter(annee_scolaire=annee_active)
        paiements = paiements.filter(inscription__annee_scolaire=annee_active)

    total_eleves = Eleve.objects.count()
    total_groupes = Groupe.objects.count()
    total_niveaux = Niveau.objects.count()
    total_inscriptions = inscriptions.count()

    # Sommes
    montant_total_paye = paiements.aggregate(total=Sum('montant'))['total'] or 0
    # reste à payer sur toutes les inscriptions
    total_reste = sum(ins.reste_a_payer for ins in inscriptions)

    # Derniers paiements
    derniers_paiements = paiements.order_by('-date_paiement')[:5]

    # Inscriptions avec impayés (reste > 0)
    impayes = [ins for ins in inscriptions if ins.reste_a_payer > 0][:5]

    # Top niveaux avec le plus d'élèves
    niveaux_stats = Niveau.objects.annotate(
        nb_eleves=Count('groupes__eleves')
    ).order_by('-nb_eleves')[:3]

    context = {
        'annee_active': annee_active,
        'total_eleves': total_eleves,
        'total_groupes': total_groupes,
        'total_niveaux': total_niveaux,
        'total_inscriptions': total_inscriptions,
        'montant_total_paye': montant_total_paye,
        'total_reste': total_reste,
        'derniers_paiements': derniers_paiements,
        'impayes': impayes,
        'niveaux_stats': niveaux_stats,
    }
    return render(request, 'dashboard/index.html', context)
