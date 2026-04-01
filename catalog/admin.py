from django.contrib import admin
from .models import Booking, Restaurant, Hall

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'contact_phone')
    list_filter = ('district',)

@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ('title', 'restaurant', 'capacity', 'min_check', 'is_available')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'event_date', 'guests_count', 'customer_phone', 'created_at')
    list_filter = ('event_date', 'guests_count')