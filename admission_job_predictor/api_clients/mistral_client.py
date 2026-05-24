"""
Mistral AI client for generating enhanced prediction insights and career advice.
Uses the Mistral chat completion API via HTTP (no SDK dependency required).
"""

import logging
import requests
from django.conf import settings

logger = logging.getLogger(__name__)

MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"
MISTRAL_MODEL = "mistral-small-latest"   # Fast, cost-efficient model


class MistralClient:
    """
    Thin wrapper around the Mistral AI REST API.
    Falls back gracefully when API key is missing or request fails.
    """

    def __init__(self):
        self.api_key = getattr(settings, 'MISTRAL_API_KEY', '')
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def _chat(self, system_prompt: str, user_prompt: str, max_tokens: int = 300) -> str:
        """
        Send a chat completion request to Mistral.
        Returns the assistant's reply as a plain string.
        """
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY is not configured.")

        payload = {
            "model": MISTRAL_MODEL,
            "max_tokens": max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
        }

        response = requests.post(
            MISTRAL_API_URL,
            headers=self.headers,
            json=payload,
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()

    def generate_admission_insight(
        self,
        region: str,
        course: str,
        gpa: float,
        probability: float,
        label: str,
    ) -> str:
        """
        Generate a personalised admission insight paragraph.
        """
        system = (
            "You are an expert academic counsellor specialising in Indian higher education. "
            "Give concise, actionable, and encouraging advice in 3-4 sentences. "
            "Do not use bullet points. Write in plain paragraphs."
        )
        user = (
            f"A student wants to study {course.replace('_', ' ')} in {region}. "
            f"Their entrance score/GPA is {gpa:.1f}/100. "
            f"Our ML model predicts a {label} admission chance ({probability*100:.1f}%). "
            "Give personalised advice on how to improve or capitalise on their chances, "
            "and mention one specific thing they should focus on right now."
        )
        return self._chat(system, user, max_tokens=250)

    def generate_career_advice(
        self,
        region: str,
        field: str,
        experience: str,
        availability_score: float,
        growth: str,
    ) -> str:
        """
        Generate career advice for the given job market context.
        """
        system = (
            "You are a senior career consultant with deep knowledge of the Indian job market. "
            "Give concise, actionable career advice in 3-4 sentences. "
            "Write in plain paragraphs, no bullet points."
        )
        exp_labels = {"entry": "entry-level", "mid": "mid-level", "senior": "senior-level"}
        exp_label = exp_labels.get(experience, "entry-level")
        user = (
            f"A {exp_label} professional is looking for jobs in {field.replace('_', ' ')} "
            f"in {region}. The job market shows a '{growth}' trend with an "
            f"availability score of {availability_score}/10. "
            "Give one specific actionable step they should take this week to improve their job prospects."
        )
        return self._chat(system, user, max_tokens=250)

    def generate_general_insight(self, prompt: str) -> str:
        """Generic insight generation for custom prompts."""
        system = (
            "You are an intelligent assistant for an Admission & Job Prediction System. "
            "Be concise and helpful."
        )
        return self._chat(system, prompt, max_tokens=300)
