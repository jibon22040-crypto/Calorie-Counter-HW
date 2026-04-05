from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    GOAL_CHOICES = (
        ('maintain', 'Maintain Weight'),
        ('lose', 'Lose Weight'),
        ('gain', 'Gain Weight'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    height = models.FloatField(help_text="Height in cm")
    weight = models.FloatField(help_text="Weight in kg")
    goal = models.CharField(max_length=10, choices=GOAL_CHOICES, default='maintain')

    def __str__(self):
        return self.user.username


class DailyCalorie(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    calories = models.IntegerField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.calories} kcal)"