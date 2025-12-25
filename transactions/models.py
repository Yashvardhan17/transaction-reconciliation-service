import uuid
from django.db import models

class Transaction(models.Model):
    SOURCE_CHOICES = [
        ('SYSTEM_A', 'System A'),
        ('SYSTEM_B', 'System B'),
    ]

    STATUS_CHOICES = [
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    external_id = models.CharField(max_length=100)

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('external_id', 'source')

    def __str__(self):
        return f"{self.external_id} - {self.source}"
