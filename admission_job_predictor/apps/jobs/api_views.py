"""REST API views for the jobs app."""

from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import JobQuery, JobMarketData
from .serializers import JobForecastInputSerializer, JobQuerySerializer, JobMarketDataSerializer
from .services import JobService


class JobForecastAPIView(APIView):
    """POST /api/v1/jobs/forecast/ — Run a job market forecast."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = JobForecastInputSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        data = serializer.validated_data
        record = JobService.generate_and_save(
            user=request.user,
            region=data['region'],
            field=data['field'],
            experience=data['experience_level'],
        )
        return Response(JobQuerySerializer(record).data, status=status.HTTP_201_CREATED)


class JobHistoryAPIView(generics.ListAPIView):
    """GET /api/v1/jobs/history/ — List user's job queries."""
    serializer_class = JobQuerySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return JobQuery.objects.filter(user=self.request.user)


class JobMarketDataAPIView(generics.ListAPIView):
    """GET /api/v1/jobs/market-data/ — Browse job market data."""
    serializer_class = JobMarketDataSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = JobMarketData.objects.all()
        region = self.request.query_params.get('region')
        field = self.request.query_params.get('field')
        if region:
            qs = qs.filter(region__icontains=region)
        if field:
            qs = qs.filter(field__icontains=field)
        return qs
