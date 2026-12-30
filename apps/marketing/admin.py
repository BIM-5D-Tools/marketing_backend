from django.contrib import admin
from django.utils.html import format_html
from .models import SiteConfig, HeroSlide, AchievementStat, PmisFeatureModule

@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ("brand_name", "hotline", "email", "address")

@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at", "updated_at")
    list_filter = ("is_active", "created_at")
    readonly_fields = ("id", "created_at", "updated_at")

@admin.register(AchievementStat)
class AchievementStatAdmin(admin.ModelAdmin):
    list_display = ("label", "number_value", "order")
    list_editable = ("number_value", "order")

@admin.register(PmisFeatureModule)
class PmisFeatureModuleAdmin(admin.ModelAdmin):
    list_display = ("name", "is_featured", "created_at")