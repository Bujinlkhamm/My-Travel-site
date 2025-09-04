from django.db import models
from django.contrib.auth.models import User


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("completed", "Completed"),
    ]

    PAYMENT_STATUS = [
        ("unpaid", "Unpaid"),
        ("paid", "Paid"),
        ("refunded", "Refunded"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    destination = models.CharField(max_length=100)   # You can later link to a Destination model

    booking_reference = models.CharField(max_length=20, unique=True, editable=False)
    booking_date = models.DateTimeField(auto_now_add=True)
    travel_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)

    num_people = models.PositiveIntegerField(default=1)
    special_requests = models.TextField(blank=True, null=True)

    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10, default="USD")

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default="unpaid")
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking {self.booking_reference} by {self.user.username}"

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            import uuid
            self.booking_reference = str(uuid.uuid4()).split("-")[0].upper()
        super().save(*args, **kwargs)
