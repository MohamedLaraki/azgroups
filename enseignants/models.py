from django.db import models
from core.models import Groupe

class Enseignant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    matiere = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    actif = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Enseignant"
        verbose_name_plural = "Enseignants"

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Affectation(models.Model):
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE, related_name='affectations')
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE, related_name='affectations')

    class Meta:
        unique_together = ('enseignant', 'groupe')
        verbose_name = "Affectation enseignant"
        verbose_name_plural = "Affectations enseignants"

    def __str__(self):
        return f"{self.enseignant} -> {self.groupe}"
