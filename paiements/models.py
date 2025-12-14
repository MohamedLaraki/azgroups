from django.db import models
from inscriptions.models import Inscription


class Paiement(models.Model):
    MODE_CHOICES = [
        ('ESPECE', 'Espèce'),
        ('CHEQUE', 'Chèque'),
    ]

    TYPE_CHOICES = [
        ('MENSUEL', 'Mensuel'),
        ('TRIMESTRIEL', 'Trimestriel'),
        ('ANNUEL', 'Annuel'),
    ]

    inscription = models.ForeignKey(
        Inscription,
        on_delete=models.CASCADE,
        related_name='paiements'   # 👈 c'est ça qui manque chez toi
    )
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    mode_paiement = models.CharField(max_length=10, choices=MODE_CHOICES, default='ESPECE')
    type_paiement = models.CharField(max_length=12, choices=TYPE_CHOICES, default='MENSUEL')
    reference = models.CharField(max_length=50, blank=True, null=True)
    commentaire = models.TextField(blank=True, null=True)
    date_paiement = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.inscription.eleve} - {self.montant} MAD"
