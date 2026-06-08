"""App configuration for notes."""

from django.apps import AppConfig


class NotesConfig(AppConfig):
    """Configuration class for the notes app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notes"
