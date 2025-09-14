from rest_framework.routers import DefaultRouter

from .views import (
    CollectViewSet,
    PaymentViewSet,
)

router = DefaultRouter()

router.register('collections', CollectViewSet)
router.register('payments', PaymentViewSet)
