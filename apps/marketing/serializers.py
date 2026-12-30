from rest_framework import serializers
from .models import SiteConfig, HeroSlide, AchievementStat, PmisFeatureModule

class SiteConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteConfig
        fields = "__all__"

class HeroSlideSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSlide
        fields = "__all__"

class AchievementStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = AchievementStat
        fields = "__all__"

class PmisFeatureModuleSerializer(serializers.ModelSerializer):
    group_display = serializers.CharField(source="get_group_display", read_only=True)

    class Meta:
        model = PmisFeatureModule
        fields = "__all__"