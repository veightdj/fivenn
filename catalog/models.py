from django.db import models
from django.contrib.sessions.models import Session

class Restaurant(models.Model):
    DISTRICT_CHOICES = [
        ('Centrs', 'Центр / Klusais centrs'),
        ('Vecriga', 'Старая Рига'),
        ('Agenskalns', 'Агенскалнс'),
        ('Mezaparks', 'Межапарк'),
        ('Jurmala', 'Юрмала'),
    ]
    name = models.CharField(max_length=200)
    district = models.CharField(max_length=20, choices=DISTRICT_CHOICES, default='Centrs')
    address = models.CharField(max_length=300)
    contact_phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to='restaurants/', blank=True, null=True, verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    def __str__(self):
        return self.name

class Subscription(models.Model):
    PLAN_CHOICES = [
        ('free', 'Free'),
        ('pro', 'Pro'),
        ('premium', 'Premium'),
    ]
    session_key = models.CharField(max_length=40, unique=True)
    plan = models.CharField(max_length=10, choices=PLAN_CHOICES, default='free')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.session_key[:10]}... - {self.plan}"
    
    class Meta:
        verbose_name = "Subscription"
        verbose_name_plural = "Subscriptions"

class Hall(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='halls')
    title = models.CharField(max_length=100)
    capacity = models.IntegerField()
    min_check = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='restaurants/', blank=True, null=True, verbose_name="Фото превью")

    def __str__(self):
        return f"{self.title} ({self.restaurant.name})"
    
class Booking(models.Model):
    hall = models.ForeignKey('Hall', on_delete=models.CASCADE, related_name='bookings')
    customer_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    customer_phone = models.CharField(max_length=20, verbose_name="Телефон")
    event_date = models.DateField(verbose_name="Дата мероприятия")
    guests_count = models.PositiveIntegerField(verbose_name="Кол-во гостей")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заявка от {self.customer_name} на {self.event_date}"