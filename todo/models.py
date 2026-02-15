from typing import Self
from django.db import models

# Create your models here.
class Task(models.Model):

  description = models.TextField()
  is_completed = models.BooleanField(default=False)

  def __str__(self):
    return self.description

