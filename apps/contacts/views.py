from rest_framework import viewsets, mixins
from .models import Contact
from .serializers import ContactSerializer

class ContactViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Contact.objects.all().order_by("-created_at")
    serializer_class = ContactSerializer