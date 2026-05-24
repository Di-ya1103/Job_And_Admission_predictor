"""Admin configuration for predictions app."""

from django.contrib import admin
from .models import AdmissionData, PredictionRecord


@admin.register(AdmissionData)
class AdmissionDataAdmin(admin.ModelAdmin):
    list_display = ('institution_name', 'course', 'region', 'year',
                    'acceptance_rate', 'cutoff_score', 'total_seats')
    list_filter = ('course', 'region', 'year')
    search_fields = ('institution_name', 'region', 'course')
    ordering = ('-year', 'region')
    list_editable = ('cutoff_score',)


@admin.register(PredictionRecord)
class PredictionRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'region', 'gpa_score',
                    'admission_chance_label', 'chance_percentage', 'status', 'created_at')
    list_filter = ('status', 'admission_chance_label', 'course')
    search_fields = ('user__email', 'region', 'course')
    readonly_fields = ('admission_probability', 'admission_chance_label',
                       'predicted_cutoff', 'recommended_institutions',
                       'ai_insight', 'created_at')
    ordering = ('-created_at',)
