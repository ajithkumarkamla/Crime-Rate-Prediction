from django.contrib import admin
from .models import Complaint

class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('id', 'crime_type', 'user', 'status', 'created_at')
    list_filter = ('status', 'crime_type', 'created_at')
    search_fields = ('description', 'address', 'user__username')

admin.site.register(Complaint, ComplaintAdmin)
