from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Recipe(models.Model):

    DIFFICULTY_CHOICES = [
        ('EA',   'Fácil'),
        ('ME', 'Media'),
        ('HA',   'Difícil'),
    ]

    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    name        = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    ingredients = models.TextField()
    time        = models.PositiveIntegerField(null=True, blank=True)
    servings    = models.PositiveIntegerField(null=True, blank=True)
    difficulty  = models.CharField(max_length=2, choices=DIFFICULTY_CHOICES, default='EA')
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name