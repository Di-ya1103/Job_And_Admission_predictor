"""REST API views for the predictions app."""

from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import PredictionRecord, AdmissionData
from .serializers import PredictionInputSerializer, PredictionRecordSerializer, AdmissionDataSerializer
from .services import PredictionService


class PredictAPIView(APIView):
    """
    POST /api/v1/predictions/predict/
    Run a new admission prediction and save the result.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PredictionInputSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        record = PredictionService.generate_and_save(
            user=request.user,
            region=data['region'],
            course=data['course'],
            gpa=data['gpa_score'],
        )
        return Response(PredictionRecordSerializer(record).data, status=status.HTTP_201_CREATED)


class PredictionHistoryAPIView(generics.ListAPIView):
    """
    GET /api/v1/predictions/history/
    List all predictions for the authenticated user.
    """
    serializer_class = PredictionRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PredictionRecord.objects.filter(user=self.request.user)


class PredictionDetailAPIView(generics.RetrieveAPIView):
    """
    GET /api/v1/predictions/<id>/
    Retrieve a specific prediction record.
    """
    serializer_class = PredictionRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PredictionRecord.objects.filter(user=self.request.user)


class AdmissionDataAPIView(generics.ListAPIView):
    """
    GET /api/v1/predictions/admission-data/
    Browse historical admission data (supports ?region= and ?course= filters).
    """
    serializer_class = AdmissionDataSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = AdmissionData.objects.all()
        region = self.request.query_params.get('region')
        course = self.request.query_params.get('course')
        if region:
            qs = qs.filter(region__icontains=region)
        if course:
            qs = qs.filter(course__icontains=course)
        return qs
