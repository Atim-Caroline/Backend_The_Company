from django.contrib import admin
from .models import User, BuyerProfile, SellerProfile, DeliveryPartnerProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "username", "email", "user_type", "is_staff")
    list_filter = ("user_type", "is_staff", "is_superuser", "is_active")
    search_fields = ("username", "email")


@admin.register(BuyerProfile)
class BuyerProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "default_address")


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "store_name", "contact_email","telegram_username")


@admin.register(DeliveryPartnerProfile)
class DeliveryPartnerProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "vehicle_type", "is_available")


