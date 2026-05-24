"""
Web views for the analytics app.
Renders the main dashboard and reports pages.
"""

import json
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from .services import AnalyticsService


@login_required
def dashboard_view(request):
    """Main dashboard with KPI stats and chart data injected as JSON."""
    stats = AnalyticsService.get_dashboard_stats(request.user)

    # Serialize chart datasets to JSON for Chart.js in the template
    chart_data = {
        'prediction_trend':      AnalyticsService.get_prediction_trend(request.user),
        'chance_distribution':   AnalyticsService.get_chance_distribution(request.user),
        'course_distribution':   AnalyticsService.get_course_distribution(request.user),
        'job_growth_by_field':   AnalyticsService.get_job_growth_by_field(),
        'salary_by_field':       AnalyticsService.get_salary_by_field(),
        'admission_rate_region': AnalyticsService.get_admission_rate_by_region(),
    }

    context = {
        'stats': stats,
        'chart_data_json': json.dumps(chart_data),
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def reports_view(request):
    """Detailed reports page."""
    stats = AnalyticsService.get_dashboard_stats(request.user)
    api_docs = [
        ('POST', '/api/v1/auth/register/',           'Register a new user'),
        ('POST', '/api/v1/auth/login/',              'Login (returns JWT tokens)'),
        ('GET',  '/api/v1/auth/profile/',            'Get / update authenticated user profile'),
        ('POST', '/api/v1/predictions/predict/',     'Run an admission prediction'),
        ('GET',  '/api/v1/predictions/history/',     'List all user predictions'),
        ('GET',  '/api/v1/predictions/<id>/',        'Retrieve single prediction'),
        ('GET',  '/api/v1/predictions/admission-data/', 'Browse historical admission data'),
        ('POST', '/api/v1/jobs/forecast/',           'Run a job market forecast'),
        ('GET',  '/api/v1/jobs/history/',            'List all user job queries'),
        ('GET',  '/api/v1/jobs/market-data/',        'Browse job market data'),
        ('GET',  '/api/v1/analytics/chart-data/',    'Fetch chart data (JSON)'),
    ]
    return render(request, 'analytics/reports.html', {'stats': stats, 'api_docs': api_docs})


# ─── API endpoint for live chart refresh ─────────────────────────────────────

@login_required
def chart_data_api(request):
    """Return JSON chart data for AJAX refresh without full page reload."""
    data = {
        'prediction_trend':      AnalyticsService.get_prediction_trend(request.user),
        'chance_distribution':   AnalyticsService.get_chance_distribution(request.user),
        'course_distribution':   AnalyticsService.get_course_distribution(request.user),
        'job_growth_by_field':   AnalyticsService.get_job_growth_by_field(),
        'salary_by_field':       AnalyticsService.get_salary_by_field(),
        'admission_rate_region': AnalyticsService.get_admission_rate_by_region(),
    }
    return JsonResponse(data)
