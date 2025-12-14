from django.contrib.auth.decorators import login_required, permission_required
from django.db import models
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Eleve
from core.models import Groupe
from django.views.generic import DetailView
from inscriptions.models import Inscription
from core.decorators import group_required
from django.http import HttpResponse
from openpyxl import Workbook
from django.template.loader import get_template
from xhtml2pdf import pisa
import datetime

    

class EleveListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = Eleve
    template_name = 'eleves/liste_eleves.html'
    context_object_name = 'eleves'
    permission_required = 'eleves.view_eleve'

    def get_queryset(self):
        qs = Eleve.objects.select_related('groupe', 'groupe__niveau')
        request = self.request
        q = self.request.GET.get('q')
        groupe_id = self.request.GET.get('groupe')

        if q:
            qs = qs.filter(
                models.Q(nom__icontains=q) |
                models.Q(prenom__icontains=q) |
                models.Q(telephone__icontains=q)
            )

        if groupe_id:
            qs = qs.filter(groupe_id=groupe_id)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        request = self.request
        context['groupes'] = Groupe.objects.all()
        context['q'] = self.request.GET.get('q', '')
        context['groupe_selected'] = self.request.GET.get('groupe', '')
        return context
    
class EleveDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = Eleve
    template_name = 'eleves/detail_eleve.html'
    context_object_name = 'eleve'
    permission_required = 'eleves.view_eleve'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        inscriptions = self.object.inscriptions.select_related(
            'groupe', 'annee_scolaire'
        )

        # On prépare aussi la liste de tous les paiements de cet élève
        paiements = []
        for ins in inscriptions:
            for p in ins.paiements.all():
                paiements.append((ins, p))

        context['inscriptions'] = inscriptions
        context['paiements'] = paiements
        return context


class EleveCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = Eleve
    fields = ['groupe', 'nom', 'prenom', 'date_naissance',
              'adresse', 'telephone', 'actif']
    template_name = 'eleves/eleve_form.html'
    success_url = reverse_lazy('eleves:liste_eleves')
    permission_required = 'eleves.add_eleve'
    


class EleveUpdateView(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    model = Eleve
    fields = ['groupe', 'nom', 'prenom', 'date_naissance',
              'adresse', 'telephone', 'actif']
    template_name = 'eleves/eleve_form.html'
    success_url = reverse_lazy('eleves:liste_eleves')
    permission_required = 'eleves.change_eleve'


class EleveDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = Eleve
    template_name = 'eleves/eleve_confirm_delete.html'
    success_url = reverse_lazy('eleves:liste_eleves')
    permission_required = 'eleves.delete_eleve'



def export_eleves_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Élèves"

    # En-têtes
    headers = [
        "Nom complet",
        "Niveau",
        "Groupe",
        "Date de naissance",
        "Téléphone",
        "Email",
    ]
    ws.append(headers)

    # Données
    eleves = Eleve.objects.select_related("groupe", "groupe__niveau")

    for e in eleves:
        ws.append([
            str(e),  # __str__ de Eleve = nom complet normalement
            getattr(e.groupe.niveau, "nom", "") if e.groupe else "",
            getattr(e.groupe, "nom", ""),
            e.date_naissance.strftime("%d/%m/%Y") if getattr(e, "date_naissance", None) else "",
            getattr(e, "telephone", ""),
            getattr(e, "email", ""),
        ])

    # Réponse HTTP
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    filename = f"eleves_{datetime.date.today().isoformat()}.xlsx"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    wb.save(response)
    return response


def export_eleves_pdf(request):
    eleves = Eleve.objects.select_related("groupe", "groupe__niveau")

    template = get_template("eleves/eleves_pdf.html")  # à créer
    html = template.render({"eleves": eleves})

    response = HttpResponse(content_type="application/pdf")
    filename = f"eleves_{datetime.date.today().isoformat()}.pdf"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse("Erreur lors de la génération du PDF", status=500)

    return response
