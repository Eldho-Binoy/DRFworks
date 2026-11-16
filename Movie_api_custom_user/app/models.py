from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Movie(models.Model):
    title=models.CharField(max_length=20)
    director=models.CharField(max_length=30)
    year=models.IntegerField()
    runtime=models.IntegerField()
    language=models.CharField(max_length=20)
    rating=models.FloatField()

    #image=models.ImageField(upload_to="movies",null=True)

class CustomUser(AbstractUser):
    phone=models.CharField(max_length=20,null=True,blank=True)
    address=models.TextField(null=True,blank=True)