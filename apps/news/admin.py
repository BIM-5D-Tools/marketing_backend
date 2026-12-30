from django.contrib import admin
from .models import NewsArticle

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "is_featured")
    list_filter = ("is_featured", "created_at")
    readonly_fields = ("slug",)