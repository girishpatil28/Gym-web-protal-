from django.db import models
from django.contrib.auth.models import User

class Trainer(models.Model):
    SPECIALIZATION_CHOICES = [
        ('strength', 'Strength Training'),
        ('cardio', 'Cardio Training'),
        ('yoga', 'Yoga'),
        ('crossfit', 'CrossFit'),
        ('boxing', 'Boxing'),
        ('pilates', 'Pilates'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=20, choices=SPECIALIZATION_CHOICES)
    experience_years = models.IntegerField()
    bio = models.TextField()
    image = models.ImageField(upload_to='trainers/', blank=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.specialization}"
