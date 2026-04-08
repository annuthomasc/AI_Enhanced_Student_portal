from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

# Create your models here.

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    dob = models.DateField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    country = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    hobbies = models.JSONField()
    avatar = models.ImageField(upload_to='avatars/')

    def __str__(self):
        return self.first_name
    
class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    fee = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class StudentProfile(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    signup_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course}"
    
class Contact(models.Model):
    name=models.CharField(max_length=100,null=False)
    email=models.EmailField()
    subject=models.CharField(max_length=100)
    message = models.TextField() 
    
    def __str__(self):
        return self.name