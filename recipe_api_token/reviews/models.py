from django.db import models
from django.contrib.auth.models import User
from recipes.models import Recipe


class Reviews(models.Model):
    comment=models.TextField()
    rating=models.FloatField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    recipe=models.ForeignKey(Recipe,on_delete=models.CASCADE)
    created=models.DateField(auto_now_add=True,null=True)

    def __str__(self):
        return self.user.username