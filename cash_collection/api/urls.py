from rest_framework.routers import DefaultRouter

from .views import (
    CollectViewSet,
    
)

router = DefaultRouter()

router.register('collections', CollectViewSet)
# router.register('new_collection', )