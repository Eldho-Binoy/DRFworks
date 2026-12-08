from rest_framework import serializers
from django.contrib.auth.models import User
class RegisterUser(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password','email']
        read_only_fields=['id']


    def create(self, validated_data):
        u=User.objects.create_user(**validated_data)
        u.save()
        return u

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields = ['username', 'email']
        read_only_fields = ['id']

