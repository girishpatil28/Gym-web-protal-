from django.db import models

class GymInfo(models.Model):
    name = models.CharField(max_length=200, default="PowerFit Gym")
    description = models.TextField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    opening_hours = models.CharField(max_length=100)
    established_year = models.IntegerField()
    
    def __str__(self):
        return self.name

class GymImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gym_images/')
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
