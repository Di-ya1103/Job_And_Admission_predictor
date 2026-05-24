"""Serializers for the predictions app."""

from rest_framework import serializers
from .models import PredictionRecord, AdmissionData


class PredictionInputSerializer(serializers.Serializer):
    """Validates incoming prediction request data."""
    region = serializers.CharField(max_length=100)
    course = serializers.CharField(max_length=100)
    gpa_score = serializers.FloatField(min_value=0, max_value=100)


class PredictionRecordSerializer(serializers.ModelSerializer):
    """Serializes a saved prediction record for API responses."""
    chance_percentage = serializers.ReadOnlyField()
    user_email = serializers.SerializerMethodField()

    class Meta:
        model = PredictionRecord
        fields = (
            'id', 'user_email', 'region', 'course', 'gpa_score',
            'admission_probability', 'chance_percentage', 'admission_chance_label',
            'predicted_cutoff', 'recommended_institutions',
            'ai_insight', 'status', 'created_at',
        )
        read_only_fields = ('id', 'user_email', 'status', 'created_at')

    def get_user_email(self, obj):
        return obj.user.email


class AdmissionDataSerializer(serializers.ModelSerializer):
    """Serializes historical admission data."""

    class Meta:
        model = AdmissionData
        fields = '__all__'
