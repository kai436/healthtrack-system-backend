from rest_framework import viewsets
from .models import HealthRecord
from .serializers import HealthRecordSerializer
from rest_framework.permissions import IsAuthenticated

class HealthRecordViewSet(viewsets.ModelViewSet):
    queryset = HealthRecord.objects.all()
    serializer_class = HealthRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HealthRecord.objects.filter(user=self.request.user)