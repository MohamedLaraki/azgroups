from django.db import models
from core.models import Groupe
from parents.models import Parent

class Eleve(models.Model):
    groupe = models.ForeignKey(Groupe, on_delete=models.PROTECT, related_name='eleves')
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField(null=True, blank=True)
    adresse = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    parents = models.ManyToManyField(
        Parent,
        related_name="eleves",
        blank=True,
        help_text="Parents / responsables légaux de l'élève"
    )

    class Meta:
        verbose_name = "Élève"
        verbose_name_plural = "Élèves"

    def __str__(self):
        return f"{self.prenom} {self.nom}"
