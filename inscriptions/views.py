from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render
from .models import Inscription
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.db import models
from django.urls import reverse_lazy
from .forms import InscriptionCreateForm
from core.models import AnneeScolaire, Groupe ,Niveau
from eleves.models import Eleve
from django.shortcuts import redirect
from django.http import HttpResponse
from django.template.loader import get_template
from openpyxl import Workbook
from xhtml2pdf import pisa
import datetime




@login_required
@permission_required('inscriptions.view_inscription', raise_exception=True)
def liste_inscriptions(request):
    inscriptions = Inscription.objects.select_related(
        'eleve', 'groupe', 'groupe__niveau', 'annee_scolaire'
    )
    return render(request, 'inscriptions/liste_inscriptions.html', {'inscriptions': inscriptions})

class InscriptionsEnAttenteListView(LoginRequiredMixin, ListView):
    model = Inscription
    template_name = 'inscriptions/inscriptions_en_attente.html'
    context_object_name = 'inscriptions'
    

    def get_queryset(self):
        qs = Inscription.objects.select_related(
            'eleve', 'groupe', 'annee_scolaire', 'niveau_demande'
        ).filter(statut__in=['PREINSCRIT', 'VALIDE'])

        q = self.request.GET.get('q')
        niveau_id = self.request.GET.get('niveau')
        groupe_id = self.request.GET.get('groupe')
        annee_id = self.request.GET.get('annee')

        if q:
            qs = qs.filter(
                models.Q(eleve__nom__icontains=q) |
                models.Q(eleve__prenom__icontains=q) |
                models.Q(tuteur_nom_prenom__icontains=q)
            )

        if niveau_id:
            qs = qs.filter(niveau_demande_id=niveau_id)

        if groupe_id:
            qs = qs.filter(groupe_id=groupe_id)

        if annee_id:
            qs = qs.filter(annee_scolaire_id=annee_id)

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        r = self.request
        ctx['niveaux'] = Niveau.objects.all()
        ctx['groupes'] = Groupe.objects.all()
        ctx['annees'] = AnneeScolaire.objects.all()
        ctx['q'] = r.GET.get('q', '')
        ctx['niveau_selected'] = r.GET.get('niveau', '')
        ctx['groupe_selected'] = r.GET.get('groupe', '')
        ctx['annee_selected'] = r.GET.get('annee', '')
        return ctx



class InscriptionListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = Inscription
    template_name = 'inscriptions/liste_inscriptions.html'
    context_object_name = 'inscriptions'
    allowed_groups = ['Direction', 'Secrétariat']
    permission_required = 'inscriptions.view_inscription'

    def get_queryset(self):
        qs = Inscription.objects.select_related(
            'eleve', 'groupe', 'groupe__niveau', 'annee_scolaire', 'niveau_demande'
        )

        r = self.request
        q = r.GET.get('q')
        niveau_id = r.GET.get('niveau')
        groupe_id = r.GET.get('groupe')
        annee_id = r.GET.get('annee')
        etat = r.GET.get('etat')  # 👈 filtre spécial

        if q:
            qs = qs.filter(
                models.Q(eleve__nom__icontains=q) |
                models.Q(eleve__prenom__icontains=q) |
                models.Q(tuteur_nom_prenom__icontains=q)
            )

        if niveau_id:
            qs = qs.filter(groupe__niveau_id=niveau_id)

        if groupe_id:
            qs = qs.filter(groupe_id=groupe_id)

        if annee_id:
            qs = qs.filter(annee_scolaire_id=annee_id)

        # 👇 gestion des inscriptions "en attente"
        if etat == 'attente':
            qs = qs.filter(statut__in=['PREINSCRIT', 'VALIDE'])
        elif etat == 'finalise':
            qs = qs.filter(statut='FINALISE')
        elif etat == 'resilie':
            qs = qs.filter(statut='RESILIE')

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        r = self.request
        ctx['niveaux'] = Niveau.objects.all()
        ctx['groupes'] = Groupe.objects.all()
        ctx['annees'] = AnneeScolaire.objects.all()
        ctx['q'] = r.GET.get('q', '')
        ctx['niveau_selected'] = r.GET.get('niveau', '')
        ctx['groupe_selected'] = r.GET.get('groupe', '')
        ctx['annee_selected'] = r.GET.get('annee', '')
        ctx['etat'] = r.GET.get('etat', '')
        return ctx

class InscriptionCreateView(LoginRequiredMixin, PermissionRequiredMixin ,CreateView):
    model = Inscription
    form_class = InscriptionCreateForm
    template_name = 'inscriptions/inscription_form.html'
    success_url = reverse_lazy('inscriptions:liste_inscriptions')
    permission_required = 'inscriptions.add_inscription'

    def form_valid(self, form):
        # 1️⃣ Créer l'élève à partir des infos saisies
        eleve = Eleve.objects.create(
            groupe=form.cleaned_data['groupe'],
            nom=form.cleaned_data['eleve_nom'],
            prenom=form.cleaned_data['eleve_prenom'],
            # Tu peux mapper téléphone_contact vers téléphone de l'élève si tu veux :
            telephone=form.cleaned_data.get('telephone_contact', ''),
            actif=True,
        )

        # 2️⃣ Créer l'inscription liée à cet élève
        inscription = form.save(commit=False)
        inscription.eleve = eleve
        inscription.save()

        return redirect(self.success_url)


class InscriptionUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = Inscription
    # 👉 on inclut tous les champs de l'inscription (pas nom/prénom élève)
    fields = [
        'groupe',
        'annee_scolaire',
        'niveau_demande',
        'dernier_etablissement',
        'tuteur_nom_prenom',
        'telephone_contact',
        'description',
        'statut',
        'frais_scolarite',
    ]
    template_name = 'inscriptions/inscription_form.html'
    success_url = reverse_lazy('inscriptions:liste_inscriptions')
    permission_required = 'inscriptions.change_inscription'

class InscriptionDeleteView(LoginRequiredMixin,PermissionRequiredMixin, DeleteView):
    model = Inscription
    template_name = 'inscriptions/inscription_confirm_delete.html'
    success_url = reverse_lazy('inscriptions:liste_inscriptions')
    permission_required = 'inscriptions.delete_inscription'




# ---------------------- EXPORT EXCEL ----------------------

def export_inscriptions_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Inscriptions"

    # En-têtes
    headers = [
        "Élève",
        "Groupe",
        "Niveau",
        "Année scolaire",
        "Statut",
        "Frais scol.",
        "Montant payé",
        "Reste à payer",
        "Date d'inscription",
        "Tuteur",
        "Téléphone",
        "Dernier établissement",
        "Description",
    ]

    ws.append(headers)

    inscriptions = Inscription.objects.select_related(
        "eleve", "groupe", "groupe__niveau", "annee_scolaire"
    )

    for ins in inscriptions:
        ws.append([
            str(ins.eleve),                           # Élève
            str(ins.groupe),                          # Groupe
            str(ins.groupe.niveau),                   # Niveau (toString du modèle Niveau)
            str(ins.annee_scolaire),                  # 👈 plus .nom : on affiche __str__
            float(ins.frais_scolarite),               # Frais
            float(ins.montant_paye),                  # Montant payé (propriété dans ton modèle)
            float(ins.reste_a_payer),                 # Reste à payer (propriété)
            ins.date_inscription.strftime("%d/%m/%Y") if ins.date_inscription else "",
            getattr(ins.eleve, "tuteur_nom", ""),     # champs optionnels
            getattr(ins.eleve, "tuteur_tel", ""),
            getattr(ins.eleve, "dernier_etablissement", ""),
            getattr(ins.eleve, "description", ""),
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    filename = f"inscriptions_{datetime.date.today().isoformat()}.xlsx"
    response["Content-Disposition"] = f'attachment; filename=\"{filename}\"'

    wb.save(response)
    return response



# ---------------------- EXPORT PDF ----------------------

def export_inscriptions_pdf(request):
    inscriptions = Inscription.objects.select_related(
        "eleve", "groupe", "groupe__niveau", "annee_scolaire"
    )

    template = get_template("inscriptions/inscriptions_pdf.html")
    html = template.render({"inscriptions": inscriptions})

    response = HttpResponse(content_type="application/pdf")
    filename = f"inscriptions_{datetime.date.today().isoformat()}.pdf"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse("Erreur PDF", status=500)

    return response
