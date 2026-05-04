from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Member(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    phone = models.IntegerField(null=True)
    def __str__(self):
        return f"{self.firstname} {self.lastname}"


class Resume(models.Model):
    file=models.FileField(upload_to='resumes/')
    uploaded_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.file.name
    

class ResumeResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null = True, blank=True)
    file = models.FileField(upload_to="resumes/", null=True, blank=True)

    skills = models.TextField()
    matched_skills = models.TextField()
    missing_skills = models.TextField()
    score = models.FloatField()
    recommended_jobs = models.TextField()
    feedback = models.TextField(null=True, blank=True)
    role = models.CharField(max_length=100, null=True, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add= True)
    
    def __str__(self):
        return f"Resume Result - {self.score}%"