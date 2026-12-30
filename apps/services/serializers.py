# backend/apps/services/serializers.py
from rest_framework import serializers
from .models import BimServiceDetail, BimServiceGallery

class BimServiceGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = BimServiceGallery
        fields = ["id", "stage_tag", "image", "order"]

class BimServiceDetailSerializer(serializers.ModelSerializer):
    gallery_items = BimServiceGallerySerializer(many=True, read_only=True)
    category_label = serializers.CharField(source="get_category_display", read_only=True)

    class Meta:
        model = BimServiceDetail
        fields = "__all__"