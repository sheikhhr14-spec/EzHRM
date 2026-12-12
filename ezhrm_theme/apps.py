"""
AppConfig for the ezhrm_theme app
"""

from django.apps import AppConfig
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class EzThemeConfig(AppConfig):
    """App configuration class for ezhrm_theme."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "ezhrm_theme"
    verbose_name = _("Appearance")

    def ready(self):
        """Run app initialization logic (executed after Django setup).
        Used to auto-register URLs and connect signals if required.
        """
        try:
            # Auto-register this app's URLs and add to installed apps
            from django.urls import include, path

            from ezhrm.urls import urlpatterns

            settings.APPS.append(("ezhrm_theme"))
            # Add app URLs to main urlpatterns
            urlpatterns.append(
                path("theme/", include("ezhrm_theme.urls")),
            )

            __import__("ezhrm_theme.signals")
        except Exception as e:
            import logging

            logging.warning("EzThemeConfig.ready failed: %s", e)

        super().ready()
