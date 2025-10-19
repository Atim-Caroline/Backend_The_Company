from django.db import models


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"
        DELIVERED = "delivered", "Delivered"

    buyer = models.ForeignKey("accounts.BuyerProfile", on_delete=models.PROTECT, related_name="orders")
    seller = models.ForeignKey("accounts.SellerProfile", on_delete=models.PROTECT, related_name="orders")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    contact_fee_transaction = models.ForeignKey("payments.ContactFeeTransaction", on_delete=models.PROTECT, null=True, blank=True)
    placed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Order#{self.id} ({self.status})"

    @property
    def total_cents(self) -> int:
        return sum(item.subtotal_cents for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("catalog.Product", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price_cents = models.PositiveIntegerField()

    @property
    def subtotal_cents(self) -> int:
        return self.price_cents * self.quantity

    def __str__(self) -> str:
        return f"Item<{self.product} x {self.quantity}>"


