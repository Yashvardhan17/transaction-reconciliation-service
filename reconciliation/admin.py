from django.contrib import admin
from .models import ReconciliationResult

@admin.register(ReconciliationResult)
class ReconciliationResultAdmin(admin.ModelAdmin):
    list_display = ('external_id', 'issue_type', 'created_at')
    list_filter = ('issue_type',)
    search_fields = ('external_id',)
