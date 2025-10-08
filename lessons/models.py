from django.db import models
from courses.models import Course
class Lessons(models.Model):
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True )
    lesson_name = models.CharField(max_length=100 ,null=True)
    title = models.CharField(max_length=200,null=True)
    description = models.TextField(blank=True ,null=True)
    video_url = models.URLField(blank=True,null=True)
    video_file = models.FileField(upload_to='lesson_videos/', null=True, blank=True)
    document = models.FileField(upload_to='lesson_documents/', null=True, blank=True)
    
    def __str__(self):
        return f"{self.course.name} - {self.lesson_name}"