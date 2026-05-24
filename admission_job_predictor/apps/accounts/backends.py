"""
Custom authentication backend.
Allows users to log in with their EMAIL + password
instead of the default username + password.
"""

from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

User = get_user_model()


class EmailBackend(ModelBackend):
    """Authenticate using email address."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        # Accept email kwarg directly, or fall back to username field
        email = kwargs.get('email') or username
        if not email or not password:
            return None

        try:
            user = User.objects.get(email__iexact=email.strip())
        except User.DoesNotExist:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None