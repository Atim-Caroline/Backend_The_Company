from django.contrib import admin
from .models import DeliveryAssignment


@admin.register(DeliveryAssignment)
class DeliveryAssignmentAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "delivery_partner", "status", "assigned_at", "updated_at")
    list_filter = ("status",)


