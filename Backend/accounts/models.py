from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class UserType(models.TextChoices):
        BUYER = "buyer", "Buyer"
        SELLER = "seller", "Seller"
        DELIVERY_PARTNER = "delivery_partner", "Delivery Partner"

    user_type = models.CharField(max_length=32, choices=UserType.choices)


class BuyerProfile(models.Model):
    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE, related_name="buyer_profile")
    default_address = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return f"BuyerProfile<{self.user.username}>"


class SellerProfile(models.Model):
    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE, related_name="seller_profile")
    store_name = models.CharField(max_length=255)
    contact_email = models.EmailField()
    telegram_username = models.CharField(max_length=64, blank=True)
    address = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"Seller<{self.store_name}>"


class DeliveryPartnerProfile(models.Model):
    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE, related_name="delivery_partner_profile")
    vehicle_type = models.CharField(max_length=64, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"DeliveryPartner<{self.user.username}>"


