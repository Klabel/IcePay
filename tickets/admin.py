from django.contrib import admin
from .models import Session, TicketType, Booking

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('date', 'time', 'base_price', 'available_spots')
    list_filter = ('date',)

@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_modifier')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'session', 'ticket_type', 'total_price', 'is_paid', 'created_at')
    list_filter = ('session', 'is_paid')
