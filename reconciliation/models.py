import uuid
from django.db import models

class ReconciliationResult(models.Model):
    ISSUE_CHOICES = [
        ('MISSING', 'Missing Transaction'),
        ('AMOUNT_MISMATCH', 'Amount Mismatch'),
        ('STATUS_MISMATCH', 'Status Mismatch'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    external_id = models.CharField(max_length=100)
    issue_type = models.CharField(max_length=30, choices=ISSUE_CHOICES)
    details = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.external_id} - {self.issue_type}"
