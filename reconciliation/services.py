from transactions.models import Transaction
from .models import ReconciliationResult

def run_reconciliation():
    """
    Compares transactions from SYSTEM_A and SYSTEM_B
    and stores mismatches in ReconciliationResult.
    """

    # Clear old results (simple approach)
    ReconciliationResult.objects.all().delete()

    external_ids = (
        Transaction.objects
        .values_list('external_id', flat=True)
        .distinct()
    )

    for external_id in external_ids:
        txns = Transaction.objects.filter(external_id=external_id)

        system_a = txns.filter(source='SYSTEM_A').first()
        system_b = txns.filter(source='SYSTEM_B').first()

        if not system_a or not system_b:
            ReconciliationResult.objects.create(
                external_id=external_id,
                issue_type='MISSING',
                details='Transaction missing in one system'
            )
            continue

        if system_a.amount != system_b.amount:
            ReconciliationResult.objects.create(
                external_id=external_id,
                issue_type='AMOUNT_MISMATCH',
                details=f"Amount mismatch: {system_a.amount} vs {system_b.amount}"
            )
            continue

        if system_a.status != system_b.status:
            ReconciliationResult.objects.create(
                external_id=external_id,
                issue_type='STATUS_MISMATCH',
                details=f"Status mismatch: {system_a.status} vs {system_b.status}"
            )
