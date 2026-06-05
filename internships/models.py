from django.db import models
from django.contrib.auth.models import User


class Internship(models.Model):

    company = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='internships'
    )

    title = models.CharField(
        max_length=200
    )

    category = models.CharField(
        max_length=100
    )

    location = models.CharField(
        max_length=100
    )

    description = models.TextField()

    requirements = models.TextField()

    deadline = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title