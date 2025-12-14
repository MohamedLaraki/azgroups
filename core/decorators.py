# core/decorators.py

from django.contrib.auth.decorators import user_passes_test
from django.core.exceptions import PermissionDenied

def group_required(*group_names):
    """
    Autorise si :
      - utilisateur connecté
      - ET (superuser OU appartient à un des groupes donnés)
    """
    def check(u):
        if not u.is_authenticated:
            return False
        if u.is_superuser:
            return True
        if u.groups.filter(name__in=group_names).exists():
            return True
        # connecté mais pas dans les bons groupes → 403
        raise PermissionDenied
    return user_passes_test(check)
