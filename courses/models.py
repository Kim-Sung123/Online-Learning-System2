from django.db import models
from instructors.models import Instructor

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name
    
class Course(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    name = models.CharField(max_length=50, unique=True , null=True)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True) 
    tags = models.ManyToManyField(Tag, blank=True, related_name='courses')
    title = models.CharField(max_length=200, null=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', null=True)
    image = models.ImageField(blank=True, null=True, upload_to="images/")
    published_date = models.DateTimeField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    duration_hours = models.PositiveIntegerField(default=0, null=True)
    
    def __str__(self):
        return self.name
    
    @property
    def total_lessons(self):
        return self.lesson_set.count()
