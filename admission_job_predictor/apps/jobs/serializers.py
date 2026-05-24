"""Serializers for the jobs app."""

from rest_framework import serializers
from .models import JobMarketData, JobQuery


class JobForecastInputSerializer(serializers.Serializer):
    region = serializers.CharField(max_length=100)
    field = serializers.CharField(max_length=100)
    experience_level = serializers.ChoiceField(choices=['entry', 'mid', 'senior'], default='entry')


class JobQuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = JobQuery
        fields = '__all__'
        read_only_fields = ('id', 'user', 'created_at')


class JobMarketDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobMarketData
        fields = '__all__'
