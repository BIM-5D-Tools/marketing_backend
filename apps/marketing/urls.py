from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    AchievementStatViewSet,
    HeroSlideViewSet,
    PmisFeatureModuleViewSet,
    SiteConfigView,
)

router = DefaultRouter()
router.register(r"hero-banners", HeroSlideViewSet, basename="hero-banners")
router.register(r"stats", AchievementStatViewSet, basename="stats")
router.register(r"pmis-features", PmisFeatureModuleViewSet, basename="pmis-features")

urlpatterns = [
    # Đổi '/settings/' thành 'settings/' (bỏ dấu / ở đầu)
    path("settings/", SiteConfigView.as_view(), name="site-settings"),
    path("", include(router.urls)),
]