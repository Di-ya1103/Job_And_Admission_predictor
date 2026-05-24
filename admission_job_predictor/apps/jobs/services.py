"""
apps/jobs/services.py
Job forecasting using subfield-specific market data.
"""

import logging
from decimal import Decimal
from django.conf import settings
from .models import JobQuery
from .indian_companies import COMPANIES as COMPANY_DB

logger = logging.getLogger(__name__)

REGION_MULTIPLIERS = {
    "karnataka": 1.25, "maharashtra": 1.20, "delhi": 1.15, "haryana": 1.10,
    "telangana": 1.18, "andhra pradesh": 0.92, "tamil nadu": 1.05,
    "gujarat": 1.00, "punjab": 0.90, "kerala": 0.88, "west bengal": 0.88,
    "uttar pradesh": 0.85, "rajasthan": 0.82, "madhya pradesh": 0.80,
    "himachal pradesh": 0.82, "uttarakhand": 0.83, "assam": 0.78,
    "bihar": 0.75, "odisha": 0.78, "jharkhand": 0.77,
}

FIELD_ALIASES = {
    'cs': 'computer_science', 'it': 'computer_science', 'software': 'computer_science',
    'cse': 'computer_science', 'ds': 'data_science', 'ai': 'data_science',
    'ml': 'data_science', 'mba': 'business', 'finance': 'business',
    'management': 'business', 'civil': 'engineering', 'mechanical': 'engineering',
    'electrical': 'engineering', 'electronics': 'engineering', 'mbbs': 'medicine',
    'medical': 'medicine', 'healthcare': 'medicine', 'llb': 'law', 'legal': 'law',
    'humanities': 'arts', 'media': 'arts', 'journalism': 'arts',
    'bsc': 'science', 'physics': 'science', 'chemistry': 'science',
    'bdes': 'design', 'ux': 'design', 'ui': 'design',
    'b_ed': 'education', 'teaching': 'education',
}

# Fallback broad-field market data
MARKET_DATA = {
    "computer_science": {
        "entry":  {"avg_salary": 850000,  "availability": 9.2, "growth_forecast": "Growing Fast"},
        "mid":    {"avg_salary": 1600000, "availability": 8.8, "growth_forecast": "Growing Fast"},
        "senior": {"avg_salary": 4000000, "availability": 7.5, "growth_forecast": "Growing"},
    },
    "data_science": {
        "entry":  {"avg_salary": 650000,  "availability": 8.5, "growth_forecast": "Growing Fast"},
        "mid":    {"avg_salary": 2200000, "availability": 8.8, "growth_forecast": "Growing Fast"},
        "senior": {"avg_salary": 6000000, "availability": 7.8, "growth_forecast": "Growing Fast"},
    },
    "engineering": {
        "entry":  {"avg_salary": 520000,  "availability": 6.5, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1100000, "availability": 6.8, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 3200000, "availability": 6.0, "growth_forecast": "Stable"},
    },
    "medicine": {
        "entry":  {"avg_salary": 700000,  "availability": 8.0, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1800000, "availability": 7.5, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 5000000, "availability": 8.0, "growth_forecast": "Growing"},
    },
    "law": {
        "entry":  {"avg_salary": 800000,  "availability": 7.0, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1900000, "availability": 6.5, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 4500000, "availability": 6.0, "growth_forecast": "Stable"},
    },
    "business": {
        "entry":  {"avg_salary": 1200000, "availability": 7.5, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 2800000, "availability": 7.8, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 7000000, "availability": 7.0, "growth_forecast": "Stable"},
    },
    "design": {
        "entry":  {"avg_salary": 700000,  "availability": 7.5, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1800000, "availability": 7.0, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 4000000, "availability": 6.5, "growth_forecast": "Growing"},
    },
    "education": {
        "entry":  {"avg_salary": 380000,  "availability": 7.0, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1100000, "availability": 6.5, "growth_forecast": "Stable"},
        "senior": {"avg_salary": 2800000, "availability": 6.0, "growth_forecast": "Stable"},
    },
    "arts": {
        "entry":  {"avg_salary": 420000,  "availability": 6.0, "growth_forecast": "Stable"},
        "mid":    {"avg_salary": 1200000, "availability": 5.8, "growth_forecast": "Stable"},
        "senior": {"avg_salary": 3500000, "availability": 5.5, "growth_forecast": "Stable"},
    },
    "science": {
        "entry":  {"avg_salary": 480000,  "availability": 6.5, "growth_forecast": "Growing"},
        "mid":    {"avg_salary": 1200000, "availability": 6.0, "growth_forecast": "Growing"},
        "senior": {"avg_salary": 2800000, "availability": 5.8, "growth_forecast": "Growing"},
    },
}

# Salary multiplier per experience from subfield base
EXP_MULTIPLIER = {"entry": 0.6, "mid": 1.0, "senior": 2.2}


class JobService:

    @staticmethod
    def _normalize(field: str) -> str:
        f = field.lower().strip().replace(' ', '_').replace('-', '_')
        return FIELD_ALIASES.get(f, f if f in MARKET_DATA else 'computer_science')

    @staticmethod
    def _multiplier(region: str) -> float:
        r = region.lower().strip()
        for key, m in REGION_MULTIPLIERS.items():
            if key in r or r in key:
                return m
        return 0.90

    @classmethod
    def forecast_jobs(cls, region: str, field: str, experience: str,
                      subfield: str = '', parent_field: str = '') -> dict:
        """
        Build a full job forecast. If subfield is given, uses subfield-specific
        data for roles, companies, skills, salary, and insight.
        Falls back to broad field data if subfield not found.
        """
        exp = experience if experience in ('entry', 'mid', 'senior') else 'entry'
        mult = cls._multiplier(region)

        # Try subfield-specific data first
        subfield_info = {}
        if subfield:
            try:
                from .subfield_market_data import get_subfield_data
                subfield_info = get_subfield_data(subfield)
            except Exception as e:
                logger.warning("Subfield data fetch failed: %s", e)

        if subfield_info:
            # Use subfield-specific data
            base_sal = subfield_info.get('avg_salary', 800000)
            sal = Decimal(str(round(base_sal * EXP_MULTIPLIER[exp] * mult)))
            availability = subfield_info.get('availability', 7.5)
            growth = subfield_info.get('growth_forecast', 'Growing')
            insight = subfield_info.get('insight', '')
            roles = subfield_info.get('roles', [])
            top_companies = subfield_info.get('top_companies', [])
            skills = subfield_info.get('in_demand_skills', [])
            salary_range = subfield_info.get(f'salary_{exp}', '')
        else:
            # Fallback to broad field
            norm = cls._normalize(parent_field or field)
            data = MARKET_DATA.get(norm, MARKET_DATA['computer_science'])[exp]
            sal = Decimal(str(round(data['avg_salary'] * mult)))
            availability = data['availability']
            growth = data['growth_forecast']
            insight = ''
            roles = []
            top_companies = []
            skills = []
            salary_range = ''

        # Get Glassdoor-style company profiles from the parent field
        norm_parent = cls._normalize(parent_field or field)
        try:
            from .indian_companies_extra import EXTRA_COMPANIES
            profiles = {**COMPANY_DB, **EXTRA_COMPANIES}.get(
                norm_parent, COMPANY_DB.get('computer_science', {})
            )
        except Exception:
            profiles = COMPANY_DB.get(norm_parent, COMPANY_DB.get('computer_science', {}))

        return {
            'job_availability_score': availability,
            'avg_salary_estimate':    sal,
            'growth_forecast':        growth,
            'base_insight':           insight,
            'roles':                  roles,
            'top_hiring_companies':   top_companies,
            'in_demand_skills':       skills,
            'salary_range':           salary_range,
            'company_profiles':       profiles,
        }

    @classmethod
    def generate_and_save(cls, user, region: str, field: str, experience: str,
                          display_field: str = '', parent_field: str = '') -> JobQuery:

        # Determine the subfield key
        subfield_key = field if field != (parent_field or field) else ''

        forecast = cls.forecast_jobs(
            region=region, field=field, experience=experience,
            subfield=subfield_key, parent_field=parent_field or field,
        )

        ai_advice = ''
        try:
            if getattr(settings, 'MISTRAL_API_KEY', '').strip():
                from api_clients.mistral_client import MistralClient
                ai_advice = MistralClient().generate_career_advice(
                    region=region, field=display_field or field,
                    experience=experience,
                    availability_score=forecast['job_availability_score'],
                    growth=forecast['growth_forecast'],
                )
        except Exception as e:
            logger.warning("Mistral skipped: %s", e)

        if not ai_advice:
            ai_advice = forecast['base_insight']

        return JobQuery.objects.create(
            user=user,
            region=region,
            field=display_field or field,
            experience_level=experience,
            job_availability_score=forecast['job_availability_score'],
            avg_salary_estimate=forecast['avg_salary_estimate'],
            top_hiring_companies=forecast['top_hiring_companies'],
            in_demand_skills=forecast['in_demand_skills'],
            growth_forecast=forecast['growth_forecast'],
            ai_career_advice=ai_advice,
        )