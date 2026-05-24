"""API URL patterns for jobs app."""
from django.urls import path
from . import api_views

urlpatterns = [
    path('forecast/', api_views.JobForecastAPIView.as_view(), name='api-job-forecast'),
    path('history/', api_views.JobHistoryAPIView.as_view(), name='api-job-history'),
    path('market-data/', api_views.JobMarketDataAPIView.as_view(), name='api-job-market-data'),
]
