from django.db import models



class Student(models.Model):
    name= models.CharField(max_length=20)
    phone= models.CharField(max_length=10)
    email= models.EmailField()

class poduct(models.Model):
    name = models.CharField(max_length=30)
    price = models.IntegerField()

class College(models.Model):
    name= models.CharField(max_length=20)
    phone= models.CharField(max_length=10)
    email= models.EmailField()
