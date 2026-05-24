"""API URL patterns for analytics app."""

from django.urls import path
from . import views

urlpatterns = [
    path('chart-data/', views.chart_data_api, name='api-chart-data'),
]
