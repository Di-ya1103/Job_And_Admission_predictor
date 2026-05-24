"""
apps/analytics/selector_views.py
Multi-step career path selector — helps users who don't know their field.
"""

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.core.constants import REGIONS


STEP1_OPTIONS = [
    {"value": "study", "label": "Find a College / Course",
     "icon": "🎓", "sub": "I want admission guidance"},
    {"value": "work",  "label": "Find a Job / Career",
     "icon": "💼", "sub": "I want job market insights"},
    {"value": "unsure","label": "I'm Not Sure Yet",
     "icon": "🤔", "sub": "Help me figure it out"},
]


@login_required
def selector_page(request):
    return render(request, 'analytics/field_selector.html', {
        'step1_options': STEP1_OPTIONS,
        'regions':       REGIONS,
    })