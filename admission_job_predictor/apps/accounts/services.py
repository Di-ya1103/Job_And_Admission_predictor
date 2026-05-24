"""
Business logic services for the accounts app.
Separates service layer from views for clean architecture.
"""

from django.contrib.auth import get_user_model, authenticate
from django.core.exceptions import ValidationError

User = get_user_model()


class UserService:
    """Service class for user-related business logic."""

    @staticmethod
    def create_user(validated_data: dict) -> User:
        """Create a new user with hashed password."""
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    @staticmethod
    def get_user_by_email(email: str):
        """Retrieve a user by email address."""
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            return None

    @staticmethod
    def update_profile(user: User, data: dict) -> User:
        """Update user profile fields."""
        allowed_fields = ['first_name', 'last_name', 'phone', 'region',
                          'field_of_interest', 'bio', 'avatar']
        for field in allowed_fields:
            if field in data:
                setattr(user, field, data[field])
        user.save()
        return user

    @staticmethod
    def get_user_stats(user: User) -> dict:
        """Get aggregated stats for a user's dashboard."""
        from apps.predictions.models import PredictionRecord
        from apps.jobs.models import JobQuery

        prediction_count = PredictionRecord.objects.filter(user=user).count()
        job_query_count = JobQuery.objects.filter(user=user).count()
        latest_prediction = PredictionRecord.objects.filter(user=user).first()

        return {
            'total_predictions': prediction_count,
            'total_job_queries': job_query_count,
            'latest_prediction': latest_prediction,
            'member_since': user.created_at,
        }
