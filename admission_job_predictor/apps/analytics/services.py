"""
Analytics service layer.
Aggregates data from predictions and jobs apps for dashboard charts.
"""

from django.db.models import Count, Avg, Q
from django.utils import timezone
from datetime import timedelta

from apps.predictions.models import PredictionRecord, AdmissionData
from apps.jobs.models import JobQuery, JobMarketData


class AnalyticsService:
    """Aggregates data for dashboard visualizations."""

    @staticmethod
    def get_dashboard_stats(user) -> dict:
        """High-level KPI stats for the user dashboard."""
        total_predictions = PredictionRecord.objects.filter(user=user).count()
        total_job_queries = JobQuery.objects.filter(user=user).count()

        latest_prediction = PredictionRecord.objects.filter(user=user).first()
        latest_job = JobQuery.objects.filter(user=user).first()

        high_chance = PredictionRecord.objects.filter(
            user=user, admission_chance_label='High'
        ).count()

        return {
            'total_predictions': total_predictions,
            'total_job_queries': total_job_queries,
            'high_chance_count': high_chance,
            'latest_prediction': latest_prediction,
            'latest_job': latest_job,
        }

    @staticmethod
    def get_prediction_trend(user, days: int = 30) -> dict:
        """Daily prediction count over last N days for a line chart."""
        since = timezone.now() - timedelta(days=days)
        qs = (
            PredictionRecord.objects
            .filter(user=user, created_at__gte=since)
            .extra(select={'day': "date(created_at)"})
            .values('day')
            .annotate(count=Count('id'))
            .order_by('day')
        )
        labels = [str(r['day']) for r in qs]
        values = [r['count'] for r in qs]
        return {'labels': labels, 'values': values}

    @staticmethod
    def get_chance_distribution(user) -> dict:
        """Pie/doughnut chart: admission chance distribution."""
        qs = (
            PredictionRecord.objects
            .filter(user=user)
            .values('admission_chance_label')
            .annotate(count=Count('id'))
        )
        labels = [r['admission_chance_label'] or 'Unknown' for r in qs]
        values = [r['count'] for r in qs]
        return {'labels': labels, 'values': values}

    @staticmethod
    def get_course_distribution(user) -> dict:
        """Bar chart: how many predictions per course."""
        qs = (
            PredictionRecord.objects
            .filter(user=user)
            .values('course')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]
        )
        labels = [r['course'].replace('_', ' ').title() for r in qs]
        values = [r['count'] for r in qs]
        return {'labels': labels, 'values': values}

    @staticmethod
    def get_job_growth_by_field() -> dict:
        """Bar chart: average job growth rate by field (global, not per-user)."""
        qs = (
            JobMarketData.objects
            .values('field')
            .annotate(avg_growth=Avg('growth_rate'))
            .order_by('-avg_growth')[:10]
        )
        labels = [r['field'].replace('_', ' ').title() for r in qs]
        values = [round(r['avg_growth'] or 0, 2) for r in qs]
        return {'labels': labels, 'values': values}

    @staticmethod
    def get_salary_by_field() -> dict:
        """Horizontal bar chart: average salary by field."""
        qs = (
            JobMarketData.objects
            .values('field')
            .annotate(avg_sal=Avg('avg_salary'))
            .order_by('-avg_sal')[:10]
        )
        labels = [r['field'].replace('_', ' ').title() for r in qs]
        values = [float(r['avg_sal'] or 0) for r in qs]
        return {'labels': labels, 'values': values}

    @staticmethod
    def get_admission_rate_by_region() -> dict:
        """Chart: average acceptance rate per region from AdmissionData."""
        qs = (
            AdmissionData.objects
            .values('region')
            .annotate(avg_rate=Avg('acceptance_rate'))
            .order_by('-avg_rate')[:10]
        )
        labels = [r['region'] for r in qs]
        values = [round(r['avg_rate'] or 0, 1) for r in qs]
        return {'labels': labels, 'values': values}
