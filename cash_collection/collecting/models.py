from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator

User = get_user_model()


class Payment(models.Model):
    """Модель Платежа для сбора"""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор платежа',
    )
    collect = models.ForeignKey(
        'Collect',
        verbose_name='Сбор',
        on_delete=models.CASCADE,
        )
    amount = models.PositiveIntegerField(
        'Сумма платежа',
        validators=[MinValueValidator(1)],
    )
    created_at = models.DateTimeField(
        'Дата создания платежа',
        auto_now_add=True,
    )
    comment = models.CharField(
        'Комментарий (опционально)',
        max_length=128,
        blank=True,
        null=True,
    )


class Collect(models.Model):
    """Модель группового денежного сбора"""

    class Occasion(models.TextChoices):
        """Поводы для поля 'occasion' """
        BIRTHDAY = 'birthday', 'День рождения'
        WEDDING = 'wedding', 'Свадьба'

    author = models.ForeignKey(
        User,
        verbose_name='Автор сбора',
        on_delete=models.CASCADE,
    )
    title = models.CharField(
        max_length=128,
        unique=True,
        verbose_name='Название',
    )
    occasion = models.CharField(
        'Повод',
        choices=Occasion,
        max_length=128,
    )
    description = models.CharField(
        'Описание',
        max_length=1024,
    )
    planned_amount = models.PositiveIntegerField(
        'Запланированная сумма',
    )
    current_amount = models.PositiveIntegerField(
        'Собранная на данный момент сумма',
        default=0,
    )
    number_of_people = models.PositiveSmallIntegerField(
        'Количество человек, сделавших пожертвование',
        default=0,
    )
    picture = models.ImageField(
        'Обложка',
        upload_to='collecting/images',
        default=None,
    )
    date_of_completion = models.DateTimeField(
        'Дата и время завершения сбора',
    )
    collection_feed = models.ForeignKey(
        'CollectionFeed',
        verbose_name='Лента сбора',
        on_delete=models.CASCADE,
    )


class CollectionFeed(models.Model):
    """Модель ленты сбора"""

    author = models.ForeignKey(
        User,
        verbose_name='Автор сбора',
        on_delete=models.CASCADE,
    )
    amount = models.PositiveIntegerField(
        'Собранная сумма',
    )
    date_and_time = models.DateTimeField(
        'Дата и время сбора',
        auto_now_add=True,
    )
