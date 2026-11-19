from django.shortcuts import render
from rest_framework.views import APIView
from accounts import serializers
from accounts.serializers import UserSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate


#USER REGISTRATION

class UserRegister(APIView):
    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)


# class Obtain_auth_token(APIView):
#     def post(self,request):
#
#
#         #fetches username and password
#         data=request.data
#         u=data['username']
#         p=data['password']
#
#
#         #checks whether user record matching with username and password exists
#         user=authenticate(username=u,password=p)
#
#
#         #if user exist create token
#         if user:
#             token,created=Token.objects.get_or_create(user=user)
#
#         #sends token response to client
#             return Response({'token':token.key},status=status.HTTP_200_OK)
#         else:
#             return Response({"message":"Invalid credential"},status=status.HTTP_400_BAD_REQUEST)
