from django.db import models
from students.models import Student
from courses.models import Course
from lessons.models import Lessons

class Enrollments(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments', null=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments', null=True)
    enrolled_date = models.DateTimeField(auto_now_add=True, null=True)
    completed_date = models.DateTimeField(blank=True, null=True)
    progress = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    def __str__(self):
        return f"{self.student.name} - {self.course.name}"
    
class LessonProgress(models.Model):
    enrollment = models.ForeignKey(Enrollments, on_delete=models.CASCADE, related_name='lesson_progresses')
    lesson = models.ForeignKey(Lessons, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    class Meta:
        unique_together = ('enrollment', 'lesson')
        
class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.course.name} - {self.title}"
    
class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    file = models.FileField(upload_to='assignments/submissions/')
    submitted_at = models.DateTimeField(auto_now_add=True)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    feedback = models.TextField(blank=True)
    class Meta:
        unique_together = ('assignment', 'student')

class CourseReview(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('course', 'student')