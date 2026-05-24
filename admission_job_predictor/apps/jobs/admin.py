"""Admin configuration for jobs app."""
from django.contrib import admin
from .models import JobMarketData, JobQuery


@admin.register(JobMarketData)
class JobMarketDataAdmin(admin.ModelAdmin):
    list_display = ('field', 'region', 'year', 'total_jobs_posted', 'avg_salary', 'growth_rate')
    list_filter = ('field', 'region', 'year', 'experience_level')
    search_fields = ('field', 'region')


@admin.register(JobQuery)
class JobQueryAdmin(admin.ModelAdmin):
    list_display = ('user', 'field', 'region', 'experience_level', 'growth_forecast',
                    'job_availability_score', 'created_at')
    list_filter = ('growth_forecast', 'experience_level', 'field')
    search_fields = ('user__email', 'field', 'region')
    readonly_fields = ('job_availability_score', 'avg_salary_estimate', 'top_hiring_companies',
                       'in_demand_skills', 'growth_forecast', 'ai_career_advice', 'created_at')
