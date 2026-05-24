"""API URL patterns for predictions app."""

from django.urls import path
from . import api_views

urlpatterns = [
    path('predict/', api_views.PredictAPIView.as_view(), name='api-predict'),
    path('history/', api_views.PredictionHistoryAPIView.as_view(), name='api-prediction-history'),
    path('<int:pk>/', api_views.PredictionDetailAPIView.as_view(), name='api-prediction-detail'),
    path('admission-data/', api_views.AdmissionDataAPIView.as_view(), name='api-admission-data'),
]
