"""
Models for the jobs app.
Stores job market data and user job queries.
"""

from django.db import models
from django.conf import settings


class JobMarketData(models.Model):
    """Historical and current job market statistics by region and field."""

    EXPERIENCE_CHOICES = [
        ('entry', 'Entry Level (0-2 years)'),
        ('mid', 'Mid Level (3-5 years)'),
        ('senior', 'Senior Level (6+ years)'),
    ]

    region = models.CharField(max_length=100)
    field = models.CharField(max_length=100)
    year = models.IntegerField()
    total_jobs_posted = models.IntegerField(default=0)
    avg_salary = models.DecimalField(max_digits=12, decimal_places=2, help_text="Annual salary in INR/USD")
    salary_currency = models.CharField(max_length=5, default='INR')
    growth_rate = models.FloatField(help_text="YoY job growth rate in %")
    top_companies = models.JSONField(default=list, blank=True)
    required_skills = models.JSONField(default=list, blank=True)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='entry')
    remote_percentage = models.FloatField(default=0, help_text="Percentage of remote jobs")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Job Market Data'
        verbose_name_plural = 'Job Market Data Records'
        ordering = ['-year', 'region', 'field']

    def __str__(self):
        return f"{self.field} | {self.region} | {self.year}"


class JobQuery(models.Model):
    """Records each user's job market query and forecast."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='job_queries'
    )
    region = models.CharField(max_length=100)
    field = models.CharField(max_length=100)
    experience_level = models.CharField(max_length=20, default='entry')

    # Forecast outputs
    job_availability_score = models.FloatField(null=True, blank=True, help_text="0-10 scale")
    avg_salary_estimate = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    top_hiring_companies = models.JSONField(default=list, blank=True)
    in_demand_skills = models.JSONField(default=list, blank=True)
    growth_forecast = models.CharField(max_length=20, blank=True)  # Growing / Stable / Declining
    ai_career_advice = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Job Query'
        verbose_name_plural = 'Job Queries'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.email} | {self.field} | {self.region}"
