"""
Models for the predictions app.
Stores prediction inputs, outputs, and historical records.
"""

from django.db import models
from django.conf import settings


class AdmissionData(models.Model):
    """Historical admission data used for training and reference."""

    COURSE_CHOICES = [
        ('engineering', 'Engineering'),
        ('medicine', 'Medicine'),
        ('law', 'Law'),
        ('business', 'Business / MBA'),
        ('arts', 'Arts & Humanities'),
        ('science', 'Pure Sciences'),
        ('computer_science', 'Computer Science'),
        ('data_science', 'Data Science'),
        ('design', 'Design'),
        ('education', 'Education'),
    ]

    region = models.CharField(max_length=100)
    course = models.CharField(max_length=100, choices=COURSE_CHOICES)
    institution_name = models.CharField(max_length=200)
    year = models.IntegerField()
    total_seats = models.IntegerField()
    applicants = models.IntegerField()
    admitted = models.IntegerField()
    cutoff_score = models.FloatField(help_text="Minimum score required (0-100)")
    acceptance_rate = models.FloatField(help_text="Percentage admitted (0-100)")
    avg_gpa = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Admission Data'
        verbose_name_plural = 'Admission Data Records'
        ordering = ['-year', 'region']

    def __str__(self):
        return f"{self.institution_name} | {self.course} | {self.year}"

    def save(self, *args, **kwargs):
        if self.admitted and self.applicants:
            self.acceptance_rate = round((self.admitted / self.applicants) * 100, 2)
        super().save(*args, **kwargs)


class PredictionRecord(models.Model):
    """Stores each prediction made by a user."""

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='predictions'
    )
    region = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    gpa_score = models.FloatField(help_text="Applicant GPA or entrance score (0-100)")

    # Prediction outputs
    admission_probability = models.FloatField(null=True, blank=True, help_text="0.0 to 1.0")
    admission_chance_label = models.CharField(max_length=20, blank=True)  # Low / Medium / High
    predicted_cutoff = models.FloatField(null=True, blank=True)
    recommended_institutions = models.JSONField(default=list, blank=True)

    # Mistral-enhanced insight
    ai_insight = models.TextField(blank=True, help_text="AI-generated insight from Mistral")

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Prediction Record'
        verbose_name_plural = 'Prediction Records'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.email} | {self.course} | {self.region} | {self.created_at.date()}"

    @property
    def chance_percentage(self):
        if self.admission_probability is not None:
            return round(self.admission_probability * 100, 1)
        return None
