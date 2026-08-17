from django.db import models

class MoodEntry(models.Model):
    MOOD_CHOICES = [
        (-2, "Very Low"),
        (-1, "Low"),
        (0, "Okay"),
        (1, "Good"),
        (2, "Great"),
    ]
    value = models.IntegerField(choices=MOOD_CHOICES)
    note = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_value_display()} - {self.created_at:%Y-%m-%d}"

class JournalEntry(models.Model):
    title = models.CharField(max_length=150, blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title or f"Journal - {self.created_at:%Y-%m-%d}"
