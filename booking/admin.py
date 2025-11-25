from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Movie, Show, Booking

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_staff')
    search_fields = ('email', 'username', 'first_name', 'last_name')
    ordering = ('email',)

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration_minutes', 'created_at')
    search_fields = ('title',)

@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = ('movie', 'screen_name', 'date_time', 'total_seats', 'available_seats')
    list_filter = ('screen_name', 'date_time')
    search_fields = ('movie__title', 'screen_name')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'show', 'seat_number', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__email', 'show__movie__title')