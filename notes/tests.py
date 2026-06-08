"""Unit tests for the sticky notes application."""

from django.test import TestCase
from django.urls import reverse

from .forms import NoteForm
from .models import Note


class NoteModelTest(TestCase):
    """Tests for the Note model."""

    def test_note_can_be_created(self):
        """A note should be saved with a title and content."""

        note = Note.objects.create(
            title="Shopping List",
            content="Buy milk and bread",
        )

        self.assertEqual(note.title, "Shopping List")
        self.assertEqual(note.content, "Buy milk and bread")
        self.assertIsNotNone(note.created_at)

    def test_note_string_returns_title(self):
        """The string version of a note should be its title."""

        note = Note.objects.create(
            title="Study Django",
            content="Revise views and templates",
        )

        self.assertEqual(str(note), "Study Django")


class NoteFormTest(TestCase):
    """Tests for the NoteForm."""

    def test_form_is_valid_with_title_and_content(self):
        """The form should be valid when title and content are provided."""

        form = NoteForm(
            data={
                "title": "Valid Note",
                "content": "This is valid content.",
            }
        )

        self.assertTrue(form.is_valid())

    def test_form_is_invalid_without_title(self):
        """The form should not be valid if the title is missing."""

        form = NoteForm(
            data={
                "title": "",
                "content": "Content without title",
            }
        )

        self.assertFalse(form.is_valid())

    def test_form_is_invalid_without_content(self):
        """The form should not be valid if the content is missing."""

        form = NoteForm(
            data={
                "title": "Title without content",
                "content": "",
            }
        )

        self.assertFalse(form.is_valid())


class NoteViewTest(TestCase):
    """Tests for views and CRUD functionality."""

    def setUp(self):
        """Create one note that can be used in several tests."""

        self.note = Note.objects.create(
            title="First Note",
            content="This is the first test note.",
        )

    def test_note_list_view_loads_successfully(self):
        """The homepage should load and show existing notes."""

        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First Note")
        self.assertTemplateUsed(response, "notes/note_list.html")

    def test_note_detail_view_loads_successfully(self):
        """The detail page should show one selected note."""

        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First Note")
        self.assertContains(response, "This is the first test note.")
        self.assertTemplateUsed(response, "notes/note_detail.html")

    def test_note_create_view_get_request(self):
        """The create page should display the note form."""

        response = self.client.get(reverse("note_create"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create Note")
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_note_create_view_post_request(self):
        """Submitting the create form should add a new note."""

        response = self.client.post(
            reverse("note_create"),
            {
                "title": "New Note",
                "content": "New note content",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    def test_note_update_view_get_request(self):
        """The edit page should load with the existing note data."""

        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Edit Note")
        self.assertContains(response, "First Note")
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_note_update_view_post_request(self):
        """Submitting the edit form should update the selected note."""

        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {
                "title": "Updated Note",
                "content": "Updated content",
            },
        )

        self.note.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.note.title, "Updated Note")
        self.assertEqual(self.note.content, "Updated content")

    def test_note_delete_confirmation_page_loads(self):
        """The delete page should ask for confirmation first."""

        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Delete Note")
        self.assertContains(response, "First Note")
        self.assertTemplateUsed(
            response,
            "notes/note_confirm_delete.html",
        )

    def test_note_delete_post_request(self):
        """Submitting the delete form should remove the note."""

        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())

    def test_missing_note_returns_404(self):
        """A note page with an invalid id should return 404."""

        response = self.client.get(reverse("note_detail", args=[999]))

        self.assertEqual(response.status_code, 404)
