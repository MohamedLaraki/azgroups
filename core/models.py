from django.db import models

class AnneeScolaire(models.Model):
    annee_debut = models.PositiveIntegerField()
    annee_fin = models.PositiveIntegerField()
    actif = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Année scolaire"
        verbose_name_plural = "Années scolaires"

    def __str__(self):
        return f"{self.annee_debut}/{self.annee_fin}"

class Niveau(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Groupe(models.Model):
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE, related_name='groupes')
    nom = models.CharField(max_length=100)
    annee_scolaire = models.ForeignKey(AnneeScolaire, on_delete=models.PROTECT, related_name='groupes')

    def __str__(self):
        return f"{self.nom} - {self.niveau} ({self.annee_scolaire})"
