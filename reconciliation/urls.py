from django.urls import path
from .views import ReconciliationResultAPIView

urlpatterns = [
    path('reconciliation/', ReconciliationResultAPIView.as_view(), name='reconciliation-results'),
]
