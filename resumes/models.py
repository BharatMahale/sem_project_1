
from django.db import models
class Resume(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField()
    objective = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    start_year = models.CharField(max_length=10, blank=True)
    end_year = models.CharField(max_length=10, blank=True)
    bullet1 = models.CharField(max_length=240, blank=True)
    bullet2 = models.CharField(max_length=240, blank=True)
    bullet3 = models.CharField(max_length=240, blank=True)
    bullet4 = models.CharField(max_length=240, blank=True)
class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='education_items')
    institution = models.CharField(max_length=150)
    degree = models.CharField(max_length=120, blank=True)
    major = models.CharField(max_length=120, blank=True)
    minor = models.CharField(max_length=120, blank=True)
    year = models.CharField(max_length=10, blank=True)
class Skill(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=80)
