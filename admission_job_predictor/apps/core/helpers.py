"""Shared helper utilities."""

from django.utils import timezone


def format_salary(amount, currency: str = "INR") -> str:
    """Format salary as human-readable string."""
    if amount is None:
        return "N/A"
    amount = float(amount)
    if currency == "INR":
        if amount >= 100000:
            return f"₹{amount/100000:.1f}L/yr"
        return f"₹{amount:,.0f}/yr"
    return f"${amount:,.0f}/yr"


def chance_badge_class(label: str) -> str:
    """Return Bootstrap badge class for an admission chance label."""
    mapping = {
        "High":   "success",
        "Medium": "warning",
        "Low":    "danger",
    }
    return mapping.get(label, "secondary")


def growth_badge_class(label: str) -> str:
    mapping = {
        "Growing Fast": "success",
        "Growing":      "primary",
        "Stable":       "warning",
        "Declining":    "danger",
    }
    return mapping.get(label, "secondary")


def days_since(dt) -> int:
    """Return number of days since a datetime."""
    if dt is None:
        return 0
    delta = timezone.now() - dt
    return delta.days
