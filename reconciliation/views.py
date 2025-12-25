from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ReconciliationResult
from .serializers import ReconciliationResultSerializer
from .services import run_reconciliation

class ReconciliationResultAPIView(APIView):
    def get(self, request):
        run_reconciliation()
        results = ReconciliationResult.objects.all()
        serializer = ReconciliationResultSerializer(results, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
