"""Forms for the notes app."""

from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Form used for creating and updating sticky notes."""

    class Meta:
        """Connect this form to the Note model."""

        model = Note
        fields = ["title", "content"]
