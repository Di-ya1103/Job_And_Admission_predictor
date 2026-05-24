"""
ML model training utility — no pandas required.
Uses plain Python lists and numpy for data generation.

Run via management command:
    python manage.py train_model
"""

import numpy as np
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score
import logging

logger = logging.getLogger(__name__)


def generate_training_data(n_samples: int = 2000):
    """
    Generate synthetic training data as plain numpy arrays.
    Replace with real historical data in production.
    Returns (X, y) where X has columns [region, course, gpa].
    """
    rng = np.random.default_rng(42)

    regions = rng.integers(0, 10, size=n_samples)
    courses = rng.integers(0, 10, size=n_samples)
    gpas    = rng.uniform(30, 100, size=n_samples)

    # Simulate admission probability
    base_prob     = gpas / 100
    course_factor = 1 - (courses * 0.03)
    region_factor = 1 - (regions * 0.02)
    probs = np.clip(base_prob * course_factor * region_factor, 0.05, 0.95)
    admitted = (rng.random(n_samples) < probs).astype(int)

    X = np.column_stack([regions, courses, gpas])
    y = admitted
    return X, y


def train_and_save_model(model_path: Path) -> dict:
    """
    Train a RandomForest classifier pipeline and save it with joblib.
    Returns dict with accuracy, report, and model_path.
    """
    logger.info("Generating training data (%s samples)…", 3000)
    X, y = generate_training_data(n_samples=3000)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=5,
            random_state=42,
            class_weight='balanced',
        )),
    ])

    logger.info("Training RandomForest…")
    pipeline.fit(X_train, y_train)

    y_pred   = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    report   = classification_report(y_test, y_pred)

    logger.info("Accuracy: %.4f", accuracy)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, model_path)
    logger.info("Model saved → %s", model_path)

    return {
        'accuracy':   accuracy,
        'report':     report,
        'model_path': str(model_path),
    }
