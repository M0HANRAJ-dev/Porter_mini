from django.db import models

class Booking(models.Model):
    pickup = models.CharField(max_length=255)
    drop = models.CharField(max_length=255)
    vehicle_type = models.CharField(max_length=50)
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vehicle_type} | {self.pickup} → {self.drop}"
