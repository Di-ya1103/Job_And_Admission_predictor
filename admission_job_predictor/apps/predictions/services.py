"""
apps/predictions/services.py
Prediction service using ML model + real Indian college data.
"""

import logging
import joblib
import numpy as np
from pathlib import Path
from django.conf import settings

from .models import AdmissionData, PredictionRecord
from .indian_colleges import get_all_colleges_for_score as get_colleges_for_score

logger = logging.getLogger(__name__)

REGION_MAP = {
    'gujarat': 0, 'maharashtra': 1, 'rajasthan': 2, 'delhi': 3,
    'karnataka': 4, 'tamil nadu': 5, 'tamilnadu': 5, 'kerala': 6,
    'west bengal': 7, 'westbengal': 7, 'uttar pradesh': 8, 'uttarpradesh': 8,
    'madhya pradesh': 9, 'madhyapradesh': 9, 'andhra pradesh': 10,
    'telangana': 11, 'punjab': 12, 'haryana': 13, 'bihar': 14,
    'odisha': 15, 'jharkhand': 16, 'assam': 17,
    'himachal pradesh': 18, 'uttarakhand': 19,
}

COURSE_MAP = {
    'engineering': 0, 'medicine': 1, 'law': 2, 'business': 3,
    'arts': 4, 'science': 5, 'computer_science': 6,
    'data_science': 7, 'design': 8, 'education': 9,
}


class PredictionService:

    MODEL_PATH = Path(settings.ML_MODEL_PATH) / 'admission_model.pkl'
    _model = None

    @classmethod
    def _load_model(cls):
        if cls._model is None:
            if cls.MODEL_PATH.exists():
                try:
                    cls._model = joblib.load(cls.MODEL_PATH)
                    logger.info("ML model loaded from %s", cls.MODEL_PATH)
                except Exception as e:
                    logger.warning("ML model load failed: %s", e)
        return cls._model

    @staticmethod
    def _encode_region(region: str) -> int:
        return REGION_MAP.get(region.lower().strip(), 6)

    @staticmethod
    def _encode_course(course: str) -> int:
        return COURSE_MAP.get(course.lower().strip().replace(' ', '_'), 0)

    @staticmethod
    def _get_chance_label(probability: float) -> str:
        if probability >= 0.75:   return 'High'
        elif probability >= 0.45: return 'Medium'
        return 'Low'

    @classmethod
    def _fallback_prediction(cls, region: str, course: str, gpa: float) -> float:
        qs = AdmissionData.objects.filter(
            region__icontains=region.strip(),
            course__icontains=course.strip(),
        )
        if qs.exists():
            rates = list(qs.values_list('acceptance_rate', flat=True))
            avg   = sum(rates) / len(rates)
            adj   = (gpa - 60) * 0.005
            return round(min(max((avg / 100) + adj, 0.05), 0.98), 4)
        return round(min(max((gpa / 100) * 0.85 + 0.1, 0.05), 0.95), 4)

    @classmethod
    def predict_admission(cls, region: str, course: str, gpa: float) -> dict:
        model       = cls._load_model()
        probability = None

        if model:
            try:
                features    = np.array([[cls._encode_region(region),
                                         cls._encode_course(course), gpa]])
                probability = float(model.predict_proba(features)[0][1])
            except Exception as e:
                logger.error("ML prediction failed: %s", e)

        if probability is None:
            probability = cls._fallback_prediction(region, course, gpa)

        label = cls._get_chance_label(probability)

        # Get college recommendations
        colleges = get_colleges_for_score(course, gpa)

        # Get avg cutoff from DB
        qs = AdmissionData.objects.filter(
            region__icontains=region.strip(),
            course__icontains=course.strip(),
        )
        avg_cutoff = None
        if qs.exists():
            cutoffs    = [r.cutoff_score for r in qs if r.cutoff_score]
            avg_cutoff = round(sum(cutoffs) / len(cutoffs), 1) if cutoffs else None

        return {
            'admission_probability':    probability,
            'admission_chance_label':   label,
            'predicted_cutoff':         avg_cutoff,
            'colleges':                 colleges,  # dict with reach/match/safe keys
        }

    @staticmethod
    def _default_insight(label: str, course: str, region: str) -> str:
        c = course.replace('_', ' ')
        insights = {
            'High':   (f"Your profile shows strong potential for {c} programs in {region}. "
                       "Focus on maintaining scores and preparing a compelling personal statement. "
                       "Apply early — institutions often have rolling admissions."),
            'Medium': (f"Your chances for {c} in {region} are competitive. "
                       "A mix of reach, match, and safety colleges is the right strategy. "
                       "Strengthen your extracurriculars and recommendation letters."),
            'Low':    (f"The {c} admission landscape in {region} is competitive. "
                       "The safe colleges listed are excellent institutions. "
                       "Consider targeted score improvement — even 5 percentile points "
                       "can open significantly more options."),
        }
        return insights.get(label, "Complete your profile for a personalised insight.")

    @classmethod
    def generate_and_save(cls, user, region: str, course: str, gpa: float) -> PredictionRecord:
        data = cls.predict_admission(region, course, gpa)

        # Generate AI insight
        ai_insight = ''
        try:
            if getattr(settings, 'MISTRAL_API_KEY', '').strip():
                from api_clients.mistral_client import MistralClient
                ai_insight = MistralClient().generate_admission_insight(
                    region=region, course=course, gpa=gpa,
                    probability=data['admission_probability'],
                    label=data['admission_chance_label'],
                )
        except Exception as e:
            logger.warning("Mistral skipped: %s", e)

        if not ai_insight:
            ai_insight = cls._default_insight(
                data['admission_chance_label'], course, region
            )

        # Save colleges dict directly into JSONField
        # JSONField stores and retrieves Python dicts natively in Django
        colleges_data = data.get('colleges', {})

        return PredictionRecord.objects.create(
            user=user,
            region=region,
            course=course,
            gpa_score=gpa,
            admission_probability=data['admission_probability'],
            admission_chance_label=data['admission_chance_label'],
            predicted_cutoff=data['predicted_cutoff'],
            recommended_institutions=colleges_data,  # stored as JSON dict
            ai_insight=ai_insight,
            status='completed',
        )