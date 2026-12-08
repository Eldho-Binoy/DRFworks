from rest_framework import serializers
from app.models import Task
from django.contrib.auth.models import User


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields="__all__"
        read_only_fields=['id','user','created']



#FOR USER_REGISTRATION
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password','email']

    def create(self,validated_data):
        u=User.objects.create_user(**validated_data)
        u.save()
        return u
