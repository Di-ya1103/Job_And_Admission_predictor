"""
Management command: train_model
Trains the RandomForest admission model and saves it.

Usage:
    python manage.py train_model
"""

from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = "Train and save the RandomForest admission prediction model."

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("Training ML Model…"))
        try:
            from apps.predictions.utils import train_and_save_model
            model_path = Path(settings.ML_MODEL_PATH) / 'admission_model.pkl'
            metrics = train_and_save_model(model_path)
            self.stdout.write(self.style.SUCCESS(
                f"✓ Model trained and saved.\n"
                f"  Accuracy : {metrics['accuracy']:.4f}\n"
                f"  Location : {metrics['model_path']}"
            ))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"✗ Training failed: {e}"))
            raise
