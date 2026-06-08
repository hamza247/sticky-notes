"""Admin settings for the notes app."""

from django.contrib import admin

from .models import Note

admin.site.register(Note)
