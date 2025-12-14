from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from .models import Paiement
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db import models
from django.db.models import Q
from core.models import Niveau, Groupe
from inscriptions.models import Inscription
from django.http import HttpResponse
from openpyxl import Workbook
from django.template.loader import get_template
from xhtml2pdf import pisa
import datetime


# Si tu n'utilises plus cette vue fonctionnelle, tu peux même la supprimer.
@login_required
def liste_paiements(request):
    paiements = Paiement.objects.select_related('inscription', 'inscription__eleve')
    return render(request, 'paiements/liste_paiements.html', {'paiements': paiements})


class ImpayesListView(LoginRequiredMixin, ListView):
    model = Inscription
    template_name = 'paiements/impayes.html'
    context_object_name = 'inscriptions'

    def get_queryset(self):
        qs = Inscription.objects.select_related(
            'eleve', 'groupe', 'annee_scolaire'
        )

        # On garde seulement ceux qui ont un reste à payer
        impayes = [ins for ins in qs if ins.reste_a_payer > 0]

        q = self.request.GET.get('q')
        if q:
            impayes = [
                ins for ins in impayes
                if q.lower() in ins.eleve.nom.lower()
                or q.lower() in ins.eleve.prenom.lower()
            ]
        return impayes


class PaiementListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = Paiement
    template_name = 'paiements/liste_paiements.html'
    context_object_name = 'paiements'
    allowed_groups = ['Direction', 'Comptable']
    permission_required = 'paiements.view_paiement'

    def get_queryset(self):
        qs = Paiement.objects.select_related(
            'inscription',
            'inscription__eleve',
            'inscription__groupe',
            'inscription__groupe__niveau',
        )

        request = self.request
        q = request.GET.get('q')
        niveau_id = request.GET.get('niveau')
        groupe_id = request.GET.get('groupe')
        mois = request.GET.get('mois')  # format yyyy-mm

        if q:
            qs = qs.filter(
                Q(inscription__eleve__nom__icontains=q) |
                Q(inscription__eleve__prenom__icontains=q) |
                Q(reference__icontains=q)
            )

        if niveau_id:
            qs = qs.filter(inscription__groupe__niveau_id=niveau_id)

        if groupe_id:
            qs = qs.filter(inscription__groupe_id=groupe_id)

        if mois:
            try:
                year, month = mois.split('-')
                qs = qs.filter(
                    date_paiement__year=int(year),
                    date_paiement__month=int(month)
                )
            except ValueError:
                pass

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        request = self.request
        context['niveaux'] = Niveau.objects.all()
        context['groupes'] = Groupe.objects.all()
        context['niveau_selected'] = request.GET.get('niveau', '')
        context['groupe_selected'] = request.GET.get('groupe', '')
        context['mois'] = request.GET.get('mois', '')
        context['q'] = request.GET.get('q', '')

        # 👇 On calcule juste le nombre d'impayés pour le bouton
        inscriptions = Inscription.objects.select_related(
            'eleve', 'groupe', 'annee_scolaire'
        )
        impayes = [ins for ins in inscriptions if ins.reste_a_payer > 0]
        context['nb_impayes'] = len(impayes)

        return context


class PaiementCreateView(LoginRequiredMixin, CreateView):
    model = Paiement
    fields = ['inscription', 'montant', 'mode_paiement', 'type_paiement', 'reference', 'commentaire']
    template_name = 'paiements/paiement_form.html'
    success_url = reverse_lazy('paiements:liste_paiements')
    permission_required = 'paiements.add_paiement'


class PaiementUpdateView(LoginRequiredMixin, UpdateView):
    model = Paiement
    fields = ['inscription', 'montant', 'mode_paiement', 'type_paiement', 'reference', 'commentaire']
    template_name = 'paiements/paiement_form.html'
    success_url = reverse_lazy('paiements:liste_paiements')
    permission_required = 'paiements.change_paiement'


class PaiementDeleteView(LoginRequiredMixin, DeleteView):
    model = Paiement
    template_name = 'paiements/paiement_confirm_delete.html'
    success_url = reverse_lazy('paiements:liste_paiements')
    permission_required = 'paiements.delete_paiement'



# -------- EXPORT EXCEL --------

def export_paiements_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Paiements"

    # En-têtes
    headers = ["Élève", "Date paiement", "Montant", "Mode", "Référence"]
    ws.append(headers)

    # Données
    paiements = Paiement.objects.select_related('inscription__eleve')

    for p in paiements:
        ws.append([
            str(p.inscription.eleve),
            p.date_paiement.strftime("%d/%m/%Y") if p.date_paiement else "",
            float(p.montant),
            p.mode_paiement,
            p.reference or "",
        ])

    # Réponse HTTP
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    filename = f"paiements_{datetime.date.today().isoformat()}.xlsx"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    wb.save(response)
    return response


# -------- EXPORT PDF --------

def export_paiements_pdf(request):
    paiements = Paiement.objects.select_related(
        'inscription__eleve',
        'inscription__groupe',
        'inscription__groupe__niveau',
    )

    template = get_template("paiements/paiements_pdf.html")
    html = template.render({"paiements": paiements})

    response = HttpResponse(content_type='application/pdf')
    filename = f"paiements_{datetime.date.today().isoformat()}.pdf"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse("Erreur lors de la génération du PDF", status=500)

    return response
