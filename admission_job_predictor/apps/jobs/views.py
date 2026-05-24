"""apps/jobs/views.py"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import JobQuery
from .services import JobService
from .subfields import get_subfields, normalize_subfield
from .subfield_market_data import get_subfield_data, get_subfield_roles, get_subfield_companies
from apps.core.constants import REGIONS, COURSES, EXPERIENCE_LEVELS

try:
    from .indian_companies import COMPANIES as COMPANY_DB
    from .indian_companies_extra import EXTRA_COMPANIES
    ALL_COMPANIES = {**COMPANY_DB, **EXTRA_COMPANIES}
except Exception:
    ALL_COMPANIES = {}


@login_required
def jobs_view(request):
    context = {
        'regions':           REGIONS,
        'courses':           COURSES,
        'experience_levels': EXPERIENCE_LEVELS,
        'prefill_field':     request.GET.get('prefill_field', ''),
        'prefill_region':    request.GET.get('prefill_region', ''),
    }

    if request.method == 'POST':
        region         = request.POST.get('region', '').strip()
        field          = request.POST.get('field', '').strip()
        subfield       = request.POST.get('subfield', '').strip()
        subfield_label = request.POST.get('subfield_label', '').strip()
        experience     = request.POST.get('experience', 'entry').strip()

        if not region:
            messages.error(request, "Please select a region.")
            return render(request, 'jobs/jobs.html', context)
        if not field:
            messages.error(request, "Please select a field.")
            return render(request, 'jobs/jobs.html', context)

        effective_field = subfield if subfield else field
        display_field   = subfield_label if subfield_label else field

        try:
            record = JobService.generate_and_save(
                user=request.user,
                region=region,
                field=effective_field,
                experience=experience,
                display_field=display_field,
                parent_field=field,
            )
            # Store subfield and parent on session for result page
            request.session['last_job_subfield']  = subfield or field
            request.session['last_job_parent']     = field
            return redirect('job_result', pk=record.pk)
        except Exception as e:
            messages.error(request, f"Something went wrong: {e}")
            return render(request, 'jobs/jobs.html', context)

    return render(request, 'jobs/jobs.html', context)


@login_required
def job_result_view(request, pk):
    record = get_object_or_404(JobQuery, pk=pk, user=request.user)

    # Try to get subfield key from session or infer from record.field
    subfield_key  = request.session.get('last_job_subfield', '')
    parent_field  = request.session.get('last_job_parent', '')

    # Get rich subfield data
    sf_data = get_subfield_data(subfield_key) if subfield_key else {}

    # Roles from subfield data or record
    roles = sf_data.get('roles', [])

    # Skills — from subfield data or record's in_demand_skills
    skills = sf_data.get('in_demand_skills', [])
    if not skills and record.in_demand_skills:
        skills = record.in_demand_skills if isinstance(record.in_demand_skills, list) else []

    # Salary ranges from subfield data
    salary_entry  = sf_data.get('salary_entry', '')
    salary_mid    = sf_data.get('salary_mid', '')
    salary_senior = sf_data.get('salary_senior', '')

    # Company profiles — use Glassdoor-style cards from parent field
    norm_parent = normalize_subfield(parent_field or subfield_key,
                                     subfield_key or parent_field)
    profiles  = ALL_COMPANIES.get(norm_parent, ALL_COMPANIES.get('computer_science', {}))

    companies = []
    for c in profiles.get('startups', []):
        c = dict(c); c['type_key'] = 'startup'; companies.append(c)
    for c in profiles.get('mid_size', []):
        c = dict(c); c['type_key'] = 'mid'; companies.append(c)
    for c in profiles.get('big_tech', []):
        c = dict(c); c['type_key'] = 'big'; companies.append(c)

    # Live job listings from subfield top_companies
    live_companies = sf_data.get('top_companies', [])
    # If we have profile cards for these companies, match them
    matched = []
    live_names = {c.lower() for c in live_companies}
    for c in companies:
        if any(l in c['name'].lower() for l in live_names):
            matched.append(c)

    return render(request, 'jobs/result.html', {
        'record':        record,
        'companies':     companies,
        'roles':         roles,
        'skills':        skills,
        'salary_entry':  salary_entry,
        'salary_mid':    salary_mid,
        'salary_senior': salary_senior,
        'live_companies':live_companies,
        'matched':       matched,
        'subfield_name': sf_data.get('display', record.field),
    })


@login_required
def job_history_view(request):
    records = JobQuery.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'jobs/history.html', {'records': records})