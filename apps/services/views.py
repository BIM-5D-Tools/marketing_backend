# backend/apps/services/views.py
from rest_framework import viewsets
from .models import BimServiceDetail
from .serializers import BimServiceDetailSerializer

class BimServiceDetailViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BimServiceDetail.objects.filter(is_active=True).prefetch_related("gallery_items").order_by("-created_at")
    serializer_class = BimServiceDetailSerializer
    lookup_field = "category"