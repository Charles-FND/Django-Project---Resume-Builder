from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    profession = models.CharField(max_length=200, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    summary = models.TextField(blank=True)
    skills = models.TextField(blank=True, help_text='Comma separated skills')

    def __str__(self):
        return f"{self.name} - {self.user.username}"


class Experience(models.Model):
    resume = models.ForeignKey(Resume, related_name='experiences', on_delete=models.CASCADE)
    company = models.CharField(max_length=200)
    from_date = models.DateField(blank=True, null=True)
    to_date = models.DateField(blank=True, null=True)
    summary = models.TextField(blank=True)

    def __str__(self):
        return f"{self.company} ({self.from_date} - {self.to_date})"


class Education(models.Model):
    resume = models.ForeignKey(Resume, related_name='educations', on_delete=models.CASCADE)
    institution = models.CharField(max_length=255)
    year = models.IntegerField(blank=True, null=True)
    grade = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.institution} ({self.year})"
