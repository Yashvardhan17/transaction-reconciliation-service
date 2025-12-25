from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('external_id', 'source', 'amount', 'status', 'created_at')
    list_filter = ('source', 'status')
    search_fields = ('external_id',)
