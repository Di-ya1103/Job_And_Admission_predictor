"""Web URL patterns for jobs app."""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.jobs_view, name='jobs'),
    path('result/<int:pk>/', views.job_result_view, name='job_result'),
    path('history/', views.job_history_view, name='job_history'),
]
