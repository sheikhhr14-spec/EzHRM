from django.apps import AppConfig
from django.conf import settings


class EzMeetConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ezhrm_meet"
    verbose_name = "Meet"

    def ready(self):
        from django.urls import include, path

        from ezhrm.urls import urlpatterns
        from ezhrm_meet import signals

        settings.APPS.append("ezhrm_meet")

        urlpatterns.append(
            path("meet/", include("ezhrm_meet.urls")),
        )
        super().ready()
