from django.contrib import admin
from .models import ProjectCategory, Project

@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    readonly_fields = ("slug",)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "investor", "is_featured", "created_at")
    list_filter = ("category", "is_featured")
    readonly_fields = ("slug",)