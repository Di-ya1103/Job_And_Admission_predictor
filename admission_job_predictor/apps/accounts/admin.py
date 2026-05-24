"""Admin configuration for accounts app."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'username', 'full_name', 'role', 'region', 'is_active', 'created_at')
    list_filter = ('role', 'is_active', 'is_staff', 'region')
    search_fields = ('email', 'username', 'first_name', 'last_name', 'region')
    ordering = ('-created_at',)

    fieldsets = BaseUserAdmin.fieldsets + (
        ('Profile', {
            'fields': ('role', 'phone', 'region', 'field_of_interest', 'bio', 'avatar')
        }),
    )

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Profile', {
            'fields': ('email', 'role', 'region', 'field_of_interest')
        }),
    )
