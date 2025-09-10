from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .serializers import (
    CollectSerializer,
    
)
from collecting.models import (
    Collect,
    CollectionFeed,
    Payment,
)


class CollectViewSet(ModelViewSet):
    """Вью-сет для модели Collect"""

    queryset = Collect.objects.all()
    serializer_class = CollectSerializer