from django.contrib import admin
from .models import AuditLog, AuditLogItem

class AuditLogItemInline(admin.TabularInline):
    model = AuditLogItem
    extra = 0
    readonly_fields = ('activity_type', 'description', 'date_str', 'time_str', 'subject')
    can_delete = False
    
    def has_add_permission(self, request, obj):
        return False

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    inlines = [AuditLogItemInline]
    list_display = ('timestamp', 'repo_name', 'status', 'record_count', 'start_date', 'end_date')
    list_filter = ('status', 'timestamp', 'repo_name')
    search_fields = ('repo_name', 'error_message')
    readonly_fields = ('timestamp', 'repo_name', 'start_date', 'end_date', 'record_count', 'status', 'error_message')

    def has_add_permission(self, request):
        return False
        
    def has_delete_permission(self, request, obj=None):
        return False
