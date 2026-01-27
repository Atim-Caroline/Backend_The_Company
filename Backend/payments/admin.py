from django.contrib import admin
from .models import ContactFeeTransaction, DeliverySubscription


@admin.register(ContactFeeTransaction)
class ContactFeeTransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "seller", "amount_cents", "status", "created_at")
    list_filter = ("status", "created_at")


@admin.register(DeliverySubscription)
class DeliverySubscriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "delivery_owner", "status", "current_period_start", "current_period_end")
    list_filter = ("status",)


