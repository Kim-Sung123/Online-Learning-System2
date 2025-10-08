from django.db import models

class Instructor(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    date_of_birth = models.DateField(blank=True, null=True)
    address = models.TextField()
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    def __str__(self):
        return self.name
    

