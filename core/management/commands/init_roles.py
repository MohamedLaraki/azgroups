# core/management/commands/init_roles.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission

class Command(BaseCommand):
    help = "Crée les groupes (Direction, Secrétariat, Comptable) et assigne les permissions"

    def handle(self, *args, **options):
        # --- création des groupes ---
        direction, _ = Group.objects.get_or_create(name="Direction")
        secretaire, _ = Group.objects.get_or_create(name="Secrétariat")
        comptable, _ = Group.objects.get_or_create(name="Comptable")

        # codenames des permissions
        perms_direction = [
            # core.Niveau / Groupe / AnneeScolaire
            "add_niveau", "change_niveau", "delete_niveau", "view_niveau",
            "add_groupe", "change_groupe", "delete_groupe", "view_groupe",
            "add_anneescolaire", "change_anneescolaire", "delete_anneescolaire", "view_anneescolaire",

            # eleves.Eleve
            "add_eleve", "change_eleve", "delete_eleve", "view_eleve",

            # inscriptions.Inscription
            "add_inscription", "change_inscription", "delete_inscription", "view_inscription",

            # paiements.Paiement
            "add_paiement", "change_paiement", "delete_paiement", "view_paiement",

            # enseignants.Enseignant
            "add_enseignant", "change_enseignant", "delete_enseignant", "view_enseignant",
        ]

        perms_secretaire = [
            # Niveaux / groupes / années
            "add_niveau", "change_niveau", "view_niveau",
            "add_groupe", "change_groupe", "view_groupe",
            "add_anneescolaire", "change_anneescolaire", "view_anneescolaire",

            # élèves
            "add_eleve", "change_eleve", "view_eleve",

            # inscriptions
            "add_inscription", "change_inscription", "view_inscription",

            # enseignant
            "add_enseignant", "change_enseignant", "view_enseignant",

            # paiements (consultation seulement)
            "view_paiement",
        ]

        perms_comptable = [
            # paiements complet
            "add_paiement", "change_paiement", "delete_paiement", "view_paiement",

            # consultation élèves / inscriptions
            "view_eleve", "view_inscription",
        ]

        def set_perms(group, codename_list):
            perms = Permission.objects.filter(codename__in=codename_list)
            group.permissions.set(perms)
            group.save()

        set_perms(direction, perms_direction)
        set_perms(secretaire, perms_secretaire)
        set_perms(comptable, perms_comptable)

        self.stdout.write(self.style.SUCCESS("Groupes et permissions initialisés ✅"))
