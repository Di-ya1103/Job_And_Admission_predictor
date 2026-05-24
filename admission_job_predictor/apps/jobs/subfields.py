"""apps/jobs/views.py"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import JobQuery
from .services import JobService, FIELD_ALIASES
from .indian_companies import COMPANIES as COMPANY_DB
from apps.core.constants import REGIONS, COURSES, EXPERIENCE_LEVELS


@login_required
def jobs_view(request):
    context = {
        'regions': REGIONS,
        'courses': COURSES,
        'experience_levels': EXPERIENCE_LEVELS,
    }
    if request.method == 'POST':
        region     = request.POST.get('region', '').strip()
        field      = request.POST.get('field', '').strip()
        experience = request.POST.get('experience', 'entry').strip()

        if not region:
            messages.error(request, "Please select a region.")

        if not field:
            messages.error(request, "Please select a field.")
            return render(request, 'jobs/jobs.html', context)

        try:
            record = JobService.generate_and_save(
                user=request.user, region=region, field=field, experience=experience,
            )
            return redirect('job_result', pk=record.pk)
        except Exception as e:
            messages.error(request, f"Something went wrong: {e}")
            return render(request, 'jobs/jobs.html', context)

    # Support prefill from field selector
    context['prefill_field']  = request.GET.get('prefill_field', '')
    context['prefill_region'] = request.GET.get('prefill_region', '')
    return render(request, 'jobs/jobs.html', context)


@login_required
def job_result_view(request, pk):
    record = get_object_or_404(JobQuery, pk=pk, user=request.user)

    # Build flat company list with type_key for template filtering
    norm_field = field = record.field.lower().strip().replace(' ', '_')
    norm_field = FIELD_ALIASES.get(norm_field, norm_field)
    profiles   = COMPANY_DB.get(norm_field, COMPANY_DB.get('computer_science', {}))

    companies = []
    for c in profiles.get('startups', []):
        c = dict(c); c['type_key'] = 'startup'; companies.append(c)
    for c in profiles.get('mid_size', []):
        c = dict(c); c['type_key'] = 'mid'; companies.append(c)
    for c in profiles.get('big_tech', []):
        c = dict(c); c['type_key'] = 'big'; companies.append(c)

    return render(request, 'jobs/result.html', {
        'record':    record,
        'companies': companies,
    })


@login_required
def job_history_view(request):
    records = JobQuery.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'jobs/history.html', {'records': records})


def get_subfields(field: str) -> list:
    """Return sub-fields for a given broad field."""
    return SUBFIELD_MAP.get(field.lower().replace(' ', '_'), [])


def normalize_subfield(field: str, subfield: str) -> str:
    """Map subfield back to parent field for market data lookup."""
    SUBFIELD_TO_PARENT = {
        'cse_eng': 'computer_science', 'ece': 'engineering',
        'mechanical': 'engineering', 'civil': 'engineering',
        'electrical': 'engineering', 'chemical': 'engineering',
        'aerospace': 'engineering', 'ev': 'engineering',
        'semiconductor': 'engineering',
        'clinical': 'medicine', 'surgery': 'medicine', 'dentist': 'medicine',
        'pharma_med': 'medicine', 'nursing': 'medicine',
        'healthtech': 'medicine', 'radiology': 'medicine',
        'psychiatry': 'medicine', 'ayurveda': 'medicine',
        'ux_design': 'design', 'graphic': 'design', 'fashion': 'design',
        'interior': 'design', 'motion': 'design', 'industrial': 'design',
        'game_design': 'design', 'ai_design': 'design',
        'corporate_law': 'law', 'litigation': 'law', 'ipr_law': 'law',
        'tax_law': 'law', 'inhouse': 'law', 'legaltech': 'law',
        'arbitration': 'law', 'compliance': 'law',
        'consulting': 'business', 'investment_banking': 'business',
        'product_mgmt': 'business', 'marketing': 'business',
        'finance_acc': 'business', 'operations': 'business',
        'ecommerce_biz': 'business', 'hr': 'business',
        'ml_eng': 'data_science', 'data_analyst': 'data_science',
        'data_eng': 'data_science', 'llm_nlp': 'data_science',
        'mlops': 'data_science', 'bi': 'data_science', 'cv_ds': 'data_science',
        'fullstack': 'computer_science', 'backend': 'computer_science',
        'devops': 'computer_science', 'mobile': 'computer_science',
        'security': 'computer_science', 'genai': 'computer_science',
        'embedded': 'computer_science', 'gamedev': 'computer_science',
        'biotech_sci': 'science', 'pharma_sci': 'science',
        'space_sci': 'science', 'material_sci': 'science',
        'env_sci': 'science', 'chemistry_ind': 'science',
        'journalism': 'arts', 'content_writing': 'arts',
        'ott_script': 'arts', 'social_pr': 'arts',
        'ux_writing': 'arts', 'publishing': 'arts',
        'school_teach': 'education', 'coaching': 'education',
        'university': 'education', 'curriculum': 'education',
        'intl_school': 'education',
    }
    return SUBFIELD_TO_PARENT.get(subfield, field)