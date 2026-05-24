"""API URL patterns for accounts app (JWT auth + profile)."""

from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import api_views

urlpatterns = [
    path('register/', api_views.RegisterAPIView.as_view(), name='api-register'),
    path('login/', api_views.CustomTokenObtainPairView.as_view(), name='api-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('profile/', api_views.UserProfileAPIView.as_view(), name='api-profile'),
    path('logout/', api_views.LogoutAPIView.as_view(), name='api-logout'),
]
