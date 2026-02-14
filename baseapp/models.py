from django.db import models
from django.contrib.auth.models import User
 
class Booktable(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=15)
    phone = models.CharField(max_length=10)
    date = models.DateField()
    time = models.TimeField()
    guests = models.IntegerField()
    
def _str_(self):
    return f"{self.name} - {self.date}" 