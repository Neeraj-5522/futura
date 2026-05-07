from django.db import models

# Create your models here.

class Naveen(models.Model):
    name=models.CharField(max_length=200)
    price=models.IntegerField()
