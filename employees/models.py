from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    date_of_birth = models.DateField(blank=True, null=True)
    
    def __str__(self):
        return self.name
