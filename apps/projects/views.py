from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import ProjectCategory, Project
from .serializers import ProjectCategorySerializer, ProjectSerializer

class ProjectCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProjectCategory.objects.all().order_by("-created_at")
    serializer_class = ProjectCategorySerializer

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all().order_by("-created_at")
    serializer_class = ProjectSerializer
    lookup_field = "slug"
    
    @action(detail=False, methods=["get"], url_path="featured")
    def featured_projects(self, request):
        featured = self.queryset.filter(is_featured=True).order_by("-created_at")
        
        if not featured.exists():
            featured = self.queryset.order_by("-created_at")

        serializer = self.get_serializer(featured, many=True)
        return Response(serializer.data)