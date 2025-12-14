from decimal import Decimal
from django.db import models
from core.models import Groupe, AnneeScolaire   # Niveau = à corriger ici 👇
from eleves.models import Eleve
from core.models import Niveau  # ← change si ton modèle Niveau est ailleurs


class Inscription(models.Model):
    STATUT_CHOICES = [
        ('PREINSCRIT', 'Pré-inscrit'),
        ('VALIDE', 'Validé'),
        ('FINALISE', 'Finalisé'),
        ('RESILIE', 'Résilié'),
    ]

    eleve = models.ForeignKey(Eleve, on_delete=models.PROTECT, related_name='inscriptions')
    groupe = models.ForeignKey(Groupe, on_delete=models.PROTECT, related_name='inscriptions')
    annee_scolaire = models.ForeignKey(AnneeScolaire, on_delete=models.PROTECT, related_name='inscriptions')
    date_inscription = models.DateField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='PREINSCRIT')
    frais_scolarite = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Champs fiche d'inscription
    niveau_demande = models.ForeignKey(
        Niveau,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='demandes_inscription'
    )
    dernier_etablissement = models.CharField(max_length=150, blank=True)
    tuteur_nom_prenom = models.CharField(max_length=150, blank=True)
    telephone_contact = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
        unique_together = ('eleve', 'annee_scolaire')

    def __str__(self):
        return f"{self.eleve} - {self.annee_scolaire}"

    @property
    def montant_paye(self):
        # lié à Paiement.related_name = 'paiements'
        return sum((p.montant for p in self.paiements.all()), Decimal("0"))

    @property
    def reste_a_payer(self):
        reste = self.frais_scolarite - self.montant_paye
        return reste if reste > 0 else Decimal("0")
