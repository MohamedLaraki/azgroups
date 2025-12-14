# absences/models.py

from django.db import models
from inscriptions.models import Inscription  # élève + groupe + année

class Presence(models.Model):
    STATUT_CHOICES = [
        ("P", "Présent"),
        ("A", "Absent"),
        ("R", "Retard"),
        ("E", "Excusé"),
    ]
    



    inscription = models.ForeignKey(
        Inscription,
        on_delete=models.CASCADE,
        related_name="presences"
    )
    date = models.DateField()




    statut = models.CharField(
        max_length=10,
        choices=STATUT_CHOICES,
        default="PRESENT",
    )
        
    class Meta:
        verbose_name = "Présence"
        verbose_name_plural = "Présences"
        
        
    def __str__(self):
        return f"{self.inscription.eleve} - {self.date} - {self.statut}"