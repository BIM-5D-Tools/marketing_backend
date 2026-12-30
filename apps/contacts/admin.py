from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "company", "service_interest", "is_processed", "created_at")
    list_filter = ("is_processed", "service_interest", "created_at")
    list_editable = ("is_processed",)
    search_fields = ("name", "phone", "email", "company")