from django.shortcuts import render
from django.template.context_processors import request
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.serializers import RegisterUser, ProfileSerializer


# Create your views here.
class Register(APIView):
    def post(self,request):
        serializer_instance=RegisterUser(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

class ProfileView(APIView):
    permission_classes = [IsAuthenticated,]
    authentication_classes = [JWTAuthentication,]

    def get(self,request):
        serializer_instance=ProfileSerializer(request.user)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)


class LogOut(APIView):
    permission_classes = [IsAuthenticated,]
    authentication_classes = [JWTAuthentication,]
    def post(self,request):
        refresh=request.data['refresh']
        if refresh:
            try:
                refresh_token=RefreshToken(refresh)
                refresh_token.blacklist()
                return Response({'message':'logout successfully'},status=status.HTTP_200_OK)
            except:
                return Response({'message':'invalid'},status=status.HTTP_400_BAD_REQUEST)
        else:
                return Response({'message': 'refresh token required'}, status=status.HTTP_400_BAD_REQUEST)

