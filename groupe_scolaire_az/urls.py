from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path("accounts/logout/",auth_views.LogoutView.as_view(template_name="registration/logged_out.html"),name="logout",),
    path('', include('dashboard.urls')),
    path('', include('core.urls')),
    path('', include('eleves.urls')),
    path('', include('inscriptions.urls')),
    path('', include('paiements.urls')),
    path('', include('enseignants.urls')),
    path('absences/', include('absences.urls', namespace='absences')),
    path('parents/', include('parents.urls')),
    path("", include("core.urls", namespace="core")),

]
