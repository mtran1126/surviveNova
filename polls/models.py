
import datetime
from django.db import models
from django.utils import timezone
from decimal import Decimal


class Question(models.Model):
    title = models.CharField(max_length=200, default="Untitled")
    question_text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(unique=True, default=1)

    def __str__(self):
        return self.title


class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices"
    )
    choice_text = models.CharField(max_length=200)

    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=Decimal('0.00'))
    sleep = models.IntegerField(default=0)
    money = models.IntegerField(default=0)
    happiness = models.IntegerField(default=0)


class Player(models.Model):
    name = models.CharField(max_length=100)

    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=Decimal('4.00'))
    sleep = models.IntegerField(default=100)
    money = models.IntegerField(default=100)
    happiness = models.IntegerField(default=100)

    def __str__(self):
        return self.name
