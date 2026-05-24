from django.test import TestCase

from .models import Note


class NoteModelTest(TestCase):

    def test_note_creation(self):
        note = Note.objects.create(
            title="Pottery Test",
            content="Testing ceramic notes"
        )

        self.assertEqual(note.title, "Pottery Test")
        self.assertEqual(note.content, "Testing ceramic notes")

    def test_string_representation(self):
        note = Note(title="Clay Notes")
        self.assertEqual(str(note), "Clay Notes")
