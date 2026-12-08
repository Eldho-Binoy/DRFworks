from django.db import models

# Create your models here.
class Recipe(models.Model):
    recipe_name=models.CharField(max_length=20)
    ingredients=models.TextField()
    instructions=models.TextField()
    meal_type=models.CharField(max_length=20)
    cuisine=models.CharField(max_length=20)
    image=models.ImageField(upload_to="recipes",null=True,blank=True)
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.recipe_name