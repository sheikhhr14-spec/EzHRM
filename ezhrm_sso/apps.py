from django.apps import AppConfig
from django.conf import settings


class EzSsoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ezhrm_sso"
    verbose_name = "Single Sign-On"

    def ready(self):
        from django.urls import include, path

        from ezhrm.urls import urlpatterns

        settings.APPS.append("ezhrm_sso")
        urlpatterns.append(path("", include("ezhrm_sso.urls")))
        super().ready()
