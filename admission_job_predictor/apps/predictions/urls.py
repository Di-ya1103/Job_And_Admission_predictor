"""Web URL patterns for predictions app."""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.predict_view, name='predict'),
    path('result/<int:pk>/', views.prediction_result_view, name='prediction_result'),
    path('history/', views.prediction_history_view, name='prediction_history'),
]
