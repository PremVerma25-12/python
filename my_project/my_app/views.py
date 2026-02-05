from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from .models import Phone
from .serializers import PhoneSerializer 
from .permissions import IsAdmin 


class Phoneviewset(ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
  
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsAdmin]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]