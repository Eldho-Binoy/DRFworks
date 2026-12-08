from rest_framework import serializers
from reviews.models import Reviews
from recipes.serializers import RecipeSerializer
from accounts.serializers import UserSerializer

class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    recipe=RecipeSerializer(read_only=True)
    class Meta:
        model=Reviews
        fields='__all__'
        read_only_fields=['id','created','user']