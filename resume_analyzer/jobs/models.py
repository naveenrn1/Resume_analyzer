from django.db import models

# Create your models here.

class Job(models.Model):
    title=models.CharField(max_length=100)
    skills_required= models.TextField()

    def __str__(self):
        return self.title