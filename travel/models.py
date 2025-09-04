from django.db import models
from django.contrib.auth.models import User

class Destination(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')

    def __str__(self):
        return self.name

class TravelPackage(models.Model):
    title = models.CharField(max_length=200)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_days = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='packages/')

    def __str__(self):
        return self.title



class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    destination = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.destination}"
    
    

class Trip(models.Model):
    SEASONS = [
        ('Summer', 'Summer'),
        ('Winter', 'Winter'),
        ('Spring', 'Spring'),
        ('Autumn', 'Autumn'),
    ]
    REGIONS = [
        ('Gobi Desert', 'Gobi Desert'),
        ('Altai Mountains', 'Altai Mountains'),
        ('Khovsgol Lake', 'Khovsgol Lake'),
        ('Orkhon Valley', 'Orkhon Valley'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    season = models.CharField(max_length=10, choices=SEASONS)
    region = models.CharField(max_length=20, choices=REGIONS, default='Gobi Desert')
    dates = models.CharField(max_length=100)  # e.g., "14 Dec – 27 Dec ’25"
    duration_days = models.IntegerField()
    style = models.CharField(max_length=100)  # e.g., "Camping + Jeep Support"
    leaders = models.CharField(max_length=100)  # e.g., "Kim + Lhakpa"
    status = models.CharField(max_length=50, blank=True)  # e.g., "Confirmed"
    image = models.ImageField(upload_to='trips/', blank=True, null=True)
    link = models.URLField(blank=True)  # For "See More" or reviews

    def __str__(self):
        return self.title