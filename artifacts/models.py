from django.db import models

class Artifact(models.Model):
    artifact_id = models.AutoField(primary_key=True)
    classification = models.CharField(max_length=100)
    text_sequence = models.TextField()

    # Detail fields
    title = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    about = models.TextField(blank=True, null=True)
    weight = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., '3.2 kg'")
    dimensions = models.CharField(max_length=50, blank=True, null=True)
    reference = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="artifacts/images/", blank=True, null=True)


def __str__(self):
    return str(self.artifact_id)