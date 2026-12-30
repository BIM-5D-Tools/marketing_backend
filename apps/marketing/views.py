from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import SiteConfig, HeroSlide, AchievementStat, PmisFeatureModule
from .serializers import (
    SiteConfigSerializer, HeroSlideSerializer, AchievementStatSerializer, PmisFeatureModuleSerializer
)

class SiteConfigView(APIView):
    def get(self, request):
        config = SiteConfig.objects.first()
        if not config:
            return Response({})
        return Response(SiteConfigSerializer(config).data)

class HeroSlideViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HeroSlide.objects.filter(is_active=True).order_by("-created_at")
    serializer_class = HeroSlideSerializer

class AchievementStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AchievementStat.objects.all().order_by("order")
    serializer_class = AchievementStatSerializer

class PmisFeatureModuleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PmisFeatureModule.objects.all().order_by("-created_at")
    serializer_class = PmisFeatureModuleSerializer