from django.db import models
from django.utils import timezone


class Notebook(models.Model):
    """
    A model representing a notebook which can contain multiple notes.

    Attributes:
        title (str): The title of the notebook.
        created_at (datetime): The date and time when the notebook was created.
    """

    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title


class Note(models.Model):
    """
    A model representing a note within a notebook.

    Attributes:
        notebook (ForeignKey): The notebook to which this note belongs.
        title (str): The title of the note.
        content (str): The content of the note.
        created_at (datetime): The date and time when the note was created.
        modified_on (datetime): The date and time when the note was last modified.

    Methods:
        save(self, *args, **kwargs): Overrides the default save method to update the modified_on timestamp unless specified otherwise.
                                    Set skip_update_modified_on=True to skip updating the modified_on field.
    """

    notebook = models.ForeignKey(
        Notebook, related_name="notes", on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    modified_on = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        # Only update modified_on if not skipped
        if not kwargs.pop("skip_update_modified_on", False):
            self.modified_on = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
