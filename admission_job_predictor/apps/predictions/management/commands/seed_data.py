"""
Management command: seed_data
Populates the database with sample admission and job market data,
then trains and saves the ML model.

Usage:
    python manage.py seed_data
"""

import random
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand
from django.conf import settings

from apps.predictions.models import AdmissionData
from apps.jobs.models import JobMarketData


REGIONS = [
    "Gujarat", "Maharashtra", "Rajasthan", "Delhi", "Karnataka",
    "Tamil Nadu", "Kerala", "West Bengal", "Uttar Pradesh",
    "Madhya Pradesh", "Andhra Pradesh", "Telangana", "Punjab",
]

COURSES = [
    "engineering", "medicine", "law", "business", "arts",
    "science", "computer_science", "data_science", "design", "education",
]

INSTITUTIONS = {
    "engineering":      ["IIT Bombay", "NIT Surat", "BITS Pilani", "IIT Delhi", "VIT"],
    "medicine":         ["AIIMS Delhi", "JIPMER", "KEM Mumbai", "CMC Vellore", "AFMC Pune"],
    "law":              ["NLU Delhi", "NALSAR Hyderabad", "NLU Bangalore", "NUJS Kolkata", "NLU Jodhpur"],
    "business":         ["IIM Ahmedabad", "IIM Bangalore", "ISB Hyderabad", "IIM Calcutta", "XLRI"],
    "computer_science": ["IIT Bombay", "IIIT Hyderabad", "IIT Madras", "IISc Bangalore", "BITS Goa"],
    "data_science":     ["IIT Bombay", "IIIT Bangalore", "Praxis Tech", "IIM Calcutta", "NIT Trichy"],
    "arts":             ["JNU Delhi", "DU Delhi", "BHU Varanasi", "Jadavpur Kolkata", "Hyderabad Central"],
    "science":          ["IISc Bangalore", "TIFR Mumbai", "BHU Varanasi", "DU Delhi", "Pune University"],
    "design":           ["NID Ahmedabad", "IIT Bombay IDC", "NIFT Delhi", "NID Bangalore", "UID Ahmedabad"],
    "education":        ["TISS Mumbai", "BHU Varanasi", "DU Delhi", "NCERT", "IGNOU"],
}

FIELDS_SKILLS = {
    "engineering":      ["Python", "CAD", "MATLAB", "Project Management"],
    "computer_science": ["Python", "JavaScript", "Cloud", "SQL"],
    "data_science":     ["Python", "ML", "SQL", "Tableau"],
    "medicine":         ["Clinical", "Research", "Patient Care"],
    "law":              ["Legal Research", "Drafting", "Litigation"],
    "business":         ["Excel", "Finance", "Leadership"],
    "design":           ["Figma", "Adobe Suite", "UX"],
    "arts":             ["Writing", "Research", "Communication"],
    "science":          ["Lab Skills", "Data Analysis", "Statistics"],
    "education":        ["Teaching", "Curriculum", "EdTech"],
}

TOP_COMPANIES = {
    "engineering":      ["L&T", "BHEL", "Siemens", "Tata Projects", "ABB"],
    "computer_science": ["TCS", "Infosys", "Google", "Microsoft", "Wipro"],
    "data_science":     ["Amazon", "Flipkart", "Mu Sigma", "Accenture", "Deloitte"],
    "medicine":         ["Apollo", "Fortis", "AIIMS", "Medanta", "Max Healthcare"],
    "law":              ["Cyril Amarchand", "AZB", "Khaitan", "Shardul Amarchand"],
    "business":         ["McKinsey", "BCG", "Deloitte", "KPMG", "Goldman Sachs"],
    "design":           ["Zomato", "Swiggy", "Adobe", "Dunzo", "Byju's"],
    "arts":             ["TOI", "NDTV", "BBC", "HarperCollins", "Penguin"],
    "science":          ["DRDO", "ISRO", "BARC", "CSIR", "ICAR"],
    "education":        ["Byju's", "Unacademy", "Vedantu", "CBSE", "WhiteHat Jr"],
}

BASE_SALARIES = {
    "engineering": 650000, "computer_science": 900000, "data_science": 1000000,
    "medicine": 800000, "law": 750000, "business": 950000,
    "design": 550000, "arts": 420000, "science": 580000, "education": 460000,
}


class Command(BaseCommand):
    help = "Seed the database with sample admission & job data, then train the ML model."

    def add_arguments(self, parser):
        parser.add_argument('--records', type=int, default=200, help='Number of records per model')
        parser.add_argument('--train', action='store_true', help='Train & save ML model after seeding')

    def handle(self, *args, **options):
        n = options['records']
        self.stdout.write(self.style.MIGRATE_HEADING("═" * 55))
        self.stdout.write(self.style.MIGRATE_HEADING("  AJPS Data Seeder"))
        self.stdout.write(self.style.MIGRATE_HEADING("═" * 55))

        self._seed_admission_data(n)
        self._seed_job_data(n)

        if options['train']:
            self._train_model()

        self.stdout.write(self.style.SUCCESS("\n✓ Seeding complete!\n"))

    def _seed_admission_data(self, n: int):
        self.stdout.write("\n→ Seeding AdmissionData…")
        if AdmissionData.objects.count() > 0:
            self.stdout.write("  Already seeded. Skipping.")
            return

        batch = []
        for _ in range(n):
            course = random.choice(COURSES)
            region = random.choice(REGIONS)
            year   = random.randint(2019, 2024)
            seats  = random.randint(60, 500)
            ratio  = random.uniform(5, 25)   # applicants-per-seat
            apps   = int(seats * ratio)
            admitted = int(seats * random.uniform(0.7, 1.0))
            cutoff = round(random.uniform(45, 95), 1)

            batch.append(AdmissionData(
                region=region,
                course=course,
                institution_name=random.choice(INSTITUTIONS.get(course, ["Generic College"])),
                year=year,
                total_seats=seats,
                applicants=apps,
                admitted=admitted,
                cutoff_score=cutoff,
                acceptance_rate=round((admitted / apps) * 100, 2),
                avg_gpa=round(random.uniform(55, 90), 1),
            ))

        AdmissionData.objects.bulk_create(batch)
        self.stdout.write(self.style.SUCCESS(f"  ✓ Created {len(batch)} AdmissionData records."))

    def _seed_job_data(self, n: int):
        self.stdout.write("\n→ Seeding JobMarketData…")
        if JobMarketData.objects.count() > 0:
            self.stdout.write("  Already seeded. Skipping.")
            return

        exp_levels = ['entry', 'mid', 'senior']
        batch = []
        for _ in range(n):
            field  = random.choice(COURSES)
            region = random.choice(REGIONS)
            exp    = random.choice(exp_levels)
            year   = random.randint(2021, 2024)

            # Salary varies by experience
            exp_mult = {'entry': 1.0, 'mid': 1.6, 'senior': 2.4}[exp]
            salary = Decimal(str(round(BASE_SALARIES[field] * exp_mult * random.uniform(0.85, 1.2))))

            batch.append(JobMarketData(
                region=region,
                field=field,
                year=year,
                total_jobs_posted=random.randint(200, 15000),
                avg_salary=salary,
                salary_currency='INR',
                growth_rate=round(random.uniform(-2, 20), 1),
                top_companies=TOP_COMPANIES.get(field, ["TCS", "Infosys"])[:3],
                required_skills=FIELDS_SKILLS.get(field, ["Communication"])[:3],
                experience_level=exp,
                remote_percentage=round(random.uniform(5, 60), 1),
            ))

        JobMarketData.objects.bulk_create(batch)
        self.stdout.write(self.style.SUCCESS(f"  ✓ Created {len(batch)} JobMarketData records."))

    def _train_model(self):
        self.stdout.write("\n→ Training ML model…")
        try:
            from apps.predictions.utils import train_and_save_model
            model_path = Path(settings.ML_MODEL_PATH) / 'admission_model.pkl'
            metrics = train_and_save_model(model_path)
            self.stdout.write(self.style.SUCCESS(
                f"  ✓ Model trained. Accuracy: {metrics['accuracy']:.4f}"
            ))
            self.stdout.write(f"  Saved to: {metrics['model_path']}")
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"  ✗ Training failed: {e}"))
