from django.apps import AppConfig


class EzWidgetsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ezhrm_widgets"

    def ready(self):
        from ezhrm_widgets.widgets.file_widgets import patch_clearable_file_input

        patch_clearable_file_input()
