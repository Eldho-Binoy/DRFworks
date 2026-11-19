from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework.authentication import BasicAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework import serializers
from reviews import serializers
from reviews.serializers import ReviewSerializer
from rest_framework import status
from rest_framework.response import Response
from reviews.models import Reviews
from reviews.permissions import IsOwner

# Create your views here.



class CreateReview(APIView):
    authentication_classes = [TokenAuthentication,]
    permission_classes = [IsAuthenticated,]
    def post(self,request):

        u=request.user
        serializer_instance=ReviewSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save(user=u) #u=request.user
            return Response(serializer_instance.data)
        else:
            return Response(serializer_instance.errors)


class ReadReview(APIView):
    def get(self,request,pk):
        r=Reviews.objects.filter(recipe=pk)
        serializer_instance=ReviewSerializer(r,many=True)
        return Response(serializer_instance.data)



class UpdateReview(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated,IsOwner]
    def put(self,request,pk):
        r=get_object_or_404(Reviews,id=pk)
        self.check_object_permissions(request,r)
        serializer_instance=ReviewSerializer(instance=r,data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_200_OK)


class DeleteReview(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOwner]
    def delete(self,request,pk):
        r=Reviews.objects.get(id=pk)
        self.check_object_permissions(request,r)
        r.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)