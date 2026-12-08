from django.shortcuts import render
from rest_framework.views import APIView
from app.models import Task
from app.serializers import UserSerializer
from rest_framework import status
from rest_framework.response import Response
from app.serializers import TodoSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.shortcuts import get_object_or_404
from app.permissions import IsOwner
from rest_framework.permissions import IsAuthenticated
#create your views here
#USER REGISTRATION
class RegisterUser(APIView):
    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

#CREATION
class CreateTodo(APIView):
    authentication_classes=[JWTAuthentication,]
    permission_classes=[IsAuthenticated,]
    def post(self,request):
        u=request.user   #current requested user
        serializer_instance=TodoSerializer(data=request.data)  #title,description,completed
        if serializer_instance.is_valid():
            serializer_instance.save(user=u)
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)


#LISTING
class ListTodo(APIView):
    authentication_classes=[JWTAuthentication,]
    permission_classes=[IsAuthenticated,]
    def get(self,request):
        t=Task.objects.filter(user=request.user)
        serializer_instance=TodoSerializer(t,many=True)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)


#RETRIEVING
class RetrieveTodo(APIView):
    authentication_classes=[JWTAuthentication,]
    permission_classes=[IsAuthenticated,IsOwner]
    def get(self,request,pk):
        t=Task.objects.get(id=pk)
        self.check_object_permissions(request,t)
        serializer_instance=TodoSerializer(t)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)


#UPDATING
class UpdateTodo(APIView):
    authentication_classes=[JWTAuthentication,]
    permission_classes=[IsAuthenticated,IsOwner]
    def put(self,request,pk):
        t=get_object_or_404(Task,id=pk)
        self.check_object_permissions(request,t)
        serializer_instance=TodoSerializer(instance=t,data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.data, status=status.HTTP_400_BAD_REQUEST)


#DELETING
class DeleteTodo(APIView):
    authentication_classes=[JWTAuthentication,]
    permission_classes=[IsAuthenticated,IsOwner]
    def delete(self,request,pk):
        t=get_object_or_404(Task,id=pk)
        self.check_object_permissions(request,t)
        t.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class JWTlogout(APIView):
    permission_classes=[IsAuthenticated]
    authentication_classes=[JWTAuthentication]

    def post(selfself,request):
        refresh=request.data['refresh']
        if refresh:
            try:
                refresh_token=RefreshToken(refresh)
                refresh_token.blacklist()
                return Response({"Message":"logout successful"},status=status.HTTP_200_OK)
            except:
