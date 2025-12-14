# absences/views.py

from datetime import date

from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.views.generic import ListView

from inscriptions.models import Inscription
from core.models import Groupe
from .models import Presence


def marquer_presence(request):
    """Page pour marquer la présence d'un groupe pour une date donnée."""
    groupes = Groupe.objects.all().order_by('niveau__nom', 'nom')

    # date sélectionnée
    selected_date_str = request.GET.get('date')
    if selected_date_str:
        selected_date = date.fromisoformat(selected_date_str)
    else:
        selected_date = date.today()

    # groupe sélectionné
    groupe_id = request.GET.get('groupe')
    inscriptions = []
    if groupe_id:
        inscriptions = Inscription.objects.filter(
            groupe_id=groupe_id
        ).select_related('eleve', 'groupe')

    if request.method == 'POST':
        groupe_id = request.POST.get('groupe_id')
        selected_date = date.fromisoformat(request.POST.get('date'))

        for key, value in request.POST.items():
            if key.startswith('statut_'):
                insc_id = key.split('_')[1]
                statut = value  # 'P', 'A', 'R', 'E'

                inscription = Inscription.objects.get(pk=insc_id)

                Presence.objects.update_or_create(
                    inscription=inscription,
                    date=selected_date,
                    defaults={'statut': statut}
                )

        messages.success(request, "Présences enregistrées avec succès.")
        return redirect(
            f"{reverse('absences:marquer_presence')}?groupe={groupe_id}&date={selected_date}"
        )

    context = {
        'groupes': groupes,
        'inscriptions': inscriptions,
        'selected_date': selected_date,
        'selected_groupe_id': groupe_id,
    }
    return render(request, 'absences/marquer_presence.html', context)


class AbsenceListView(ListView):
    model = Presence
    template_name = 'absences/liste_absences.html'
    context_object_name = 'absences'   # IMPORTANT : le template boucle sur "absences"
    paginate_by = 30

    def get_queryset(self):
        """
        Liste des absences/retards/excusés avec filtres + tri.
        On exclut les présents.
        """
        request = self.request

        # ---- Récupération des paramètres GET ----
        date_debut = request.GET.get('date_debut')
        date_fin = request.GET.get('date_fin')
        groupe = request.GET.get('groupe')
        statut = request.GET.get('statut')
        tri = request.GET.get('tri', 'date_desc')

        # ---- Queryset de base : uniquement A / R / E ----
        qs = Presence.objects.select_related(
            'inscription__eleve',
            'inscription__groupe',
            'inscription__groupe__niveau',
        ).exclude(statut='P')

        # ---- Filtres ----
        if date_debut:
            qs = qs.filter(date__gte=date_debut)

        if date_fin:
            qs = qs.filter(date__lte=date_fin)

        if groupe:
            qs = qs.filter(inscription__groupe_id=groupe)

        if statut:
            qs = qs.filter(statut=statut)

        # ---- Tri ----
        if tri == 'date_asc':
            qs = qs.order_by('date')
        elif tri == 'date_desc':
            qs = qs.order_by('-date')
        elif tri == 'eleve_asc':
            qs = qs.order_by('inscription__eleve__nom', 'inscription__eleve__prenom')
        elif tri == 'eleve_desc':
            qs = qs.order_by('-inscription__eleve__nom', '-inscription__eleve__prenom')
        elif tri == 'groupe_asc':
            qs = qs.order_by('inscription__groupe__niveau__nom',
                             'inscription__groupe__nom')
        else:
            qs = qs.order_by('-date')

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        request = self.request
        groupes = Groupe.objects.all()

        groupe_id = request.GET.get('groupe')
        selected_groupe = None
        if groupe_id:
            selected_groupe = groupes.filter(pk=groupe_id).first()

        context.update({
            'groupes': groupes,
            'statuts': Presence.STATUT_CHOICES,

            # Pour les filtres dans le template
            'date_debut': request.GET.get('date_debut') or '',
            'date_fin': request.GET.get('date_fin') or '',
            'selected_groupe_id': groupe_id or '',
            'selected_groupe': selected_groupe,
            'selected_statut': request.GET.get('statut') or '',
            'tri': request.GET.get('tri', 'date_desc'),
        })
        return context
