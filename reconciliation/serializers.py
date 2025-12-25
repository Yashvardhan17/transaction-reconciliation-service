from rest_framework import serializers
from .models import ReconciliationResult

class ReconciliationResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReconciliationResult
        fields = '__all__'
