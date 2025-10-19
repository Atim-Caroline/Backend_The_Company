from django.contrib import admin
from .models import ContactFeeTransaction, DeliverySubscription


@admin.register(ContactFeeTransaction)
class ContactFeeTransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "seller", "amount_cents", "succeeded", "created_at")
    list_filter = ("succeeded", "created_at")


@admin.register(DeliverySubscription)
class DeliverySubscriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "is_active", "started_at", "renewed_at")
    list_filter = ("is_active",)


