from django.db import models
class Booking(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=20)
    destination=models.CharField(max_length=150)
    travel_date=models.DateField(null=True,blank=True)
    persons=models.PositiveIntegerField(default=1)
    message=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name} - {self.destination}"
class Package(models.Model):
    title=models.CharField(max_length=150); location=models.CharField(max_length=150)
    duration=models.CharField(max_length=80); price=models.CharField(max_length=80,blank=True)
    description=models.TextField(); image=models.ImageField(upload_to="packages/",blank=True,null=True)
    def __str__(self): return self.title
