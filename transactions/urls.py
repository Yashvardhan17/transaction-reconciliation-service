from django.urls import path
from .views import TransactionCreateAPIView

urlpatterns = [
    path('transactions/', TransactionCreateAPIView.as_view(), name='create-transaction'),
]
