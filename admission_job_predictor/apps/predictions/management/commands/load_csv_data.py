"""
Management command: load_csv_data
Loads admission and job market data from CSV files in sample_data/.

Usage:
    python manage.py load_csv_data
"""

import csv
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand
from django.conf import settings

from apps.predictions.models import AdmissionData
from apps.jobs.models import JobMarketData

BASE_DIR = Path(settings.BASE_DIR)


class Command(BaseCommand):
    help = "Load sample admission and job market data from CSV files."

    def handle(self, *args, **options):
        self._load_admission_data()
        self._load_job_data()
        self.stdout.write(self.style.SUCCESS("\n✓ CSV data loaded successfully!\n"))

    def _load_admission_data(self):
        path = BASE_DIR / 'sample_data' / 'admission_data.csv'
        if not path.exists():
            self.stdout.write(self.style.WARNING(f"File not found: {path}"))
            return

        count = 0
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                AdmissionData.objects.get_or_create(
                    region=row['region'],
                    course=row['course'],
                    institution_name=row['institution_name'],
                    year=int(row['year']),
                    defaults={
                        'total_seats': int(row['total_seats']),
                        'applicants': int(row['applicants']),
                        'admitted': int(row['admitted']),
                        'cutoff_score': float(row['cutoff_score']),
                        'acceptance_rate': float(row['acceptance_rate']),
                        'avg_gpa': float(row['avg_gpa']),
                    }
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"✓ Loaded {count} admission records."))

    def _load_job_data(self):
        path = BASE_DIR / 'sample_data' / 'job_market_data.csv'
        if not path.exists():
            self.stdout.write(self.style.WARNING(f"File not found: {path}"))
            return

        count = 0
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                JobMarketData.objects.get_or_create(
                    region=row['region'],
                    field=row['field'],
                    year=int(row['year']),
                    experience_level=row['experience_level'],
                    defaults={
                        'total_jobs_posted': int(row['total_jobs_posted']),
                        'avg_salary': Decimal(row['avg_salary']),
                        'salary_currency': row.get('salary_currency', 'INR'),
                        'growth_rate': float(row['growth_rate']),
                        'remote_percentage': float(row['remote_percentage']),
                        'top_companies': [],
                        'required_skills': [],
                    }
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"✓ Loaded {count} job market records."))
