from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from django.utils import timezone

User = get_user_model()


class Payment(models.Model):
    """Модель Платежа для сбора"""

    author = models.ForeignKey(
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
    target_amount = models.DecimalField(
        'Запланированная сумма',
        max_digits=13,
        decimal_places=2,
    )
    current_amount = models.DecimalField(
        'Собранная на данный момент сумма',
        max_digits=13,
        decimal_places=2,
        default=0,
    )
    donors_count = models.PositiveSmallIntegerField(
        'Количество человек, сделавших пожертвование',
        default=0,
    )
    picture = models.ImageField(
        'Обложка',
        upload_to='collecting/images',
        default=None,
    )
    end_date = models.DateTimeField(
        'Дата и время завершения сбора',
        default=timezone.now(),
    )
    created_at = models.DateTimeField(
        'Дата создания сбора',
        auto_now_add=True,
    )


class CollectionFeed(models.Model):
    """Модель ленты сбора"""
    
    collect = models.ForeignKey(
        Collect,
        verbose_name='Лента сбора',
        on_delete=models.CASCADE,
        related_name='feeds',
    )
    author = models.ForeignKey(
        User,
        verbose_name='Автор платежа',
        on_delete=models.CASCADE,
    )
    amount = models.PositiveIntegerField(
        'Собранная сумма',
    )
    date_and_time = models.DateTimeField(
        'Дата и время сбора',
        auto_now_add=True,
    )
    
    def save(self, *args, **kwargs):
        # Вызываем оригинальный save
        super().save(*args, **kwargs)
        
        # Обновляем общую сумму сбора
        self.collect.current_amount += self.amount
        self.collect.donors_count += 1
        self.collect.save()