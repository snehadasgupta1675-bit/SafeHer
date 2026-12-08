from django.conf import settings
from django.db import models
class EmergencyContact(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=25)
    relationship=models.CharField(max_length=60,blank=True)
    email=models.EmailField(blank=True)
    def __str__(self): return self.name
class EmergencyAlert(models.Model):
    STATUS=[("triggered","Triggered"),("cancelled","Cancelled"),("resolved","Resolved")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    latitude=models.DecimalField(max_digits=10,decimal_places=7,null=True,blank=True)
    longitude=models.DecimalField(max_digits=10,decimal_places=7,null=True,blank=True)
    status=models.CharField(max_length=20,choices=STATUS,default="triggered")
    created_at=models.DateTimeField(auto_now_add=True)
