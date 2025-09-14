from django.contrib.auth import get_user_model
from rest_framework import serializers

from collecting.models import (
    Collect,
    CollectionFeed,
    Payment,
)

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для модели User"""

    first_name = serializers.CharField()
    last_name = serializers.CharField()
    username = serializers.CharField(
        required=False,
        help_text='Опционально!',
    )
    email = serializers.EmailField()

    class Meta:
        fields = (
            'id',
            'first_name',
            'last_name',
            'email',
            'username',
        )
        model = User

    def create(self, validated_data):
        first_name = validated_data.pop('first_name')
        last_name = validated_data.pop('last_name')
        email = validated_data.pop('email')

        if not validated_data.pop('username', ''):
            username = email.split('@')[0]
        else:
            username = validated_data.pop('username')
        # Получаем автора или создаем его.
        author, created = User.objects.get_or_create(
            email=email,
            defaults={
                'first_name': first_name,
                'last_name': last_name,
                'username': username,
            },
        )

        return author


class PaymentSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Payment"""

    class Meta:
        fields = '__all__'
        model = Payment


class CollectionFeed(serializers.ModelSerializer):
    """Сериализатор для создания ленты сбора"""

    class Meta:
        fields = '__all__'
        model = CollectionFeed


class CollectSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Collect (Групповой сбор)"""

    author = UserSerializer(read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        fields = '__all__'
        model = Collect
        read_only_field = (
            'current_amount',
            'donors_count',
            'created_at',
        )


class CreateCollectSerializer(serializers.ModelSerializer):
    """Сериализатор для создания сбора"""

    author = UserSerializer()

    class Meta:
        fields = (
            'author',
            'target_amount',
            'title',
            'occasion',
            'description',
            'picture',
            'end_date',
        )
        model = Collect

    def create(self, validated_data):
        author = validated_data.pop('author')
        user_serializer = UserSerializer(data=author)
        user_serializer.is_valid(raise_exception=True)
        author = user_serializer.save()
        collect = Collect.objects.create(
            author=author,
            **validated_data,
        )

        return collect


class PaymentCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания платежа"""

    author = UserSerializer()
    collect = serializers.PrimaryKeyRelatedField(
        queryset=Collect.objects.all(),
    )

    class Meta:
        model = Payment
        fields = (
            'author',
            'collect',
            'amount',
            'comment',
        )
        
    def create(self, validated_data):
        # Дублируем поля для обновления суммы платежа.
        collect = validated_data['collect']
        amount = validated_data['amount']
        # Извлекаем объект пользователя и сериализируем.
        author = validated_data.pop('author')
        author_serialzer = UserSerializer(data=author)
        author_serialzer.is_valid(raise_exception=True)
        author = author_serialzer.save()
        # Создаем платежку.
        payment = Payment.objects.create(
            author=author,
            **validated_data,
        )
        from django.db.models import F
        Collect.objects.filter(id=collect.id).update(
            current_amount=F('current_amount') + amount,
        )
        collect.refresh_from_db()

        return payment
