# core/mixins.py

from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin

class RoleRequiredMixin(UserPassesTestMixin):
    allowed_groups = []  # ex: ['Direction', 'Comptable']

    def test_func(self):
        u = self.request.user
        if not u.is_authenticated:
            return False
        if u.is_superuser:
            return True
        return u.groups.filter(name__in=self.allowed_groups).exists()
