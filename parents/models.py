from django.db import models

class Parent(models.Model):
    CIVILITE_CHOICES = [
        ('M', 'Monsieur'),
        ('F', 'Madame'),
    ]

    TYPE_RESPONSABLE_CHOICES = [
        ('pere', 'Père'),
        ('mere', 'Mère'),
        ('tuteur', 'Tuteur légal'),
    ]

    civilite = models.CharField(max_length=1, choices=CIVILITE_CHOICES, blank=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    type_responsable = models.CharField(
        max_length=10,
        choices=TYPE_RESPONSABLE_CHOICES,
        default='pere'
    )

    telephone1 = models.CharField(max_length=30)
    telephone2 = models.CharField(max_length=30, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    adresse = models.CharField(max_length=255, blank=True, null=True)
    profession = models.CharField(max_length=100, blank=True, null=True)

    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Parent"
        verbose_name_plural = "Parents"
        ordering = ["nom", "prenom"]

    def __str__(self):
        return f"{self.nom} {self.prenom}"
