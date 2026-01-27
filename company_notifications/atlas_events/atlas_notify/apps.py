from django.apps import AppConfig


class AtlasNotifyConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'atlas_notify'

    def ready(self):  # This needs to be indented inside the class
        pass