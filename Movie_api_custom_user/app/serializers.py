from rest_framework import serializers
from app.models import Movie
class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model=Movie
        fields="__all__"
        read_only_fields=['id']

from django.contrib.auth.models import User
from app.models import CustomUser
class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model=CustomUser
        fields=['id','username','password','email','phone','address']
        read_only_fields=['id']