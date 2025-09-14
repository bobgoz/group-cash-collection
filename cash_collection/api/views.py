from django.shortcuts import render
from django.core.mail import send_mail
from rest_framework.viewsets import ModelViewSet

from .serializers import (
    CollectSerializer,
    CreateCollectSerializer,
    PaymentSerializer,
    PaymentCreateSerializer,
)
from collecting.models import (
    Collect,
    CollectionFeed,
    Payment,
)


class CollectViewSet(ModelViewSet):
    """Вью-сет для модели Collect"""

    queryset = Collect.objects.all()

    def get_serializer_class(self):
        if self.action == 'create':
            return CreateCollectSerializer
        else:
            return CollectSerializer


class PaymentViewSet(ModelViewSet):
    """Вью-сет для модели Payment"""

    queryset = Payment.objects.all()

    def get_serializer_class(self):
        if self.action == 'create':
            return PaymentCreateSerializer
        else:
            return PaymentSerializer
        
    