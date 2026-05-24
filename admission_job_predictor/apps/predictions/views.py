"""apps/predictions/views.py"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import PredictionRecord, AdmissionData
from .services import PredictionService
from apps.core.constants import REGIONS, COURSES


@login_required
def predict_view(request):
    if request.method == 'POST':
        region = request.POST.get('region', '').strip()
        course = request.POST.get('course', '').strip()
        gpa    = request.POST.get('gpa', '0').strip()

        errors = []
        if not region: errors.append("Please select a region.")
        if not course: errors.append("Please select a course.")
        try:
            gpa = float(gpa)
            if not (0 <= gpa <= 100):
                errors.append("Score must be between 0 and 100.")
        except ValueError:
            errors.append("Please enter a valid score.")

        if errors:
            for e in errors:
                messages.error(request, e)
        else:
            try:
                record = PredictionService.generate_and_save(
                    user=request.user, region=region, course=course, gpa=gpa,
                )
                return redirect('prediction_result', pk=record.pk)
            except Exception as e:
                messages.error(request, f"Prediction failed: {e}")

    # Support prefill from field selector
    prefill_course = request.GET.get('prefill_course', '')
    prefill_region = request.GET.get('prefill_region', '')

    return render(request, 'predictions/predict.html', {
        'regions':        REGIONS,
        'courses':        COURSES,
        'prefill_course': prefill_course,
        'prefill_region': prefill_region,
    })


@login_required
def prediction_result_view(request, pk):
    record = get_object_or_404(PredictionRecord, pk=pk, user=request.user)

    # Extract colleges from JSONField — handle both dict and empty cases
    colleges_data = record.recommended_institutions or {}

    # Safely get each bucket — JSONField returns plain Python dicts/lists
    reach = colleges_data.get('reach', []) if isinstance(colleges_data, dict) else []
    match = colleges_data.get('match', []) if isinstance(colleges_data, dict) else []
    safe  = colleges_data.get('safe',  []) if isinstance(colleges_data, dict) else []
    note  = colleges_data.get('note',  '') if isinstance(colleges_data, dict) else ''

    return render(request, 'predictions/result.html', {
        'record':       record,
        'chance_pct':   record.chance_percentage,
        'colleges_reach': reach,
        'colleges_match': match,
        'colleges_safe':  safe,
        'colleges_note':  note,
        'has_colleges':   bool(reach or match or safe),
    })


@login_required
def prediction_history_view(request):
    records = PredictionRecord.objects.filter(
        user=request.user
    ).order_by('-created_at')
    return render(request, 'predictions/history.html', {'records': records})