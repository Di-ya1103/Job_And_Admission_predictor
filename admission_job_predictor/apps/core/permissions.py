"""Custom DRF permissions."""

from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    """Allow access only if the request user owns the object, or is admin."""

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        # Support objects with `.user` FK
        return getattr(obj, 'user', None) == request.user


class IsAdminUser(BasePermission):
    """Restrict endpoint to admin/staff users only."""

    def has_permission(self, request, view):
        return request.user and request.user.is_staff
