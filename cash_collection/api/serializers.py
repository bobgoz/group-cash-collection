from rest_framework import serializers

from collecting.models import (
    Collect,
    CollectionFeed,
    Payment,
)


class CollectSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Collect (Групповой сбор)"""

    class Meta:
        fields = '__all__'
        model = Collect
