# backend/apps/services/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BimServiceDetailViewSet

router = DefaultRouter()
router.register(r"details", BimServiceDetailViewSet, basename="service-details")

urlpatterns = [
    path("", include(router.urls)),
]