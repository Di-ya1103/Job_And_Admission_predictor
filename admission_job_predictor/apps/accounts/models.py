"""
Custom User model for Admission & Job Prediction System.
Uses email as the login field instead of username.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Extended User model — email is the login credential."""

    ROLE_CHOICES = [
        ('student',      'Student'),
        ('professional', 'Professional'),
        ('admin',        'Administrator'),
    ]

    # Make email the unique login field
    email = models.EmailField(unique=True)

    role             = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    phone            = models.CharField(max_length=15, blank=True)
    region           = models.CharField(max_length=100, blank=True)
    field_of_interest= models.CharField(max_length=100, blank=True)
    bio              = models.TextField(blank=True)
    avatar           = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    # Tell Django to use email for authentication
    USERNAME_FIELD  = 'email'
    # username is still required for admin / superuser creation
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    class Meta:
        verbose_name        = 'User'
        verbose_name_plural = 'Users'
        ordering            = ['-created_at']

    def __str__(self):
        return f"{self.get_full_name()} <{self.email}>"

    @property
    def full_name(self):
        name = self.get_full_name().strip()
        return name if name else self.username