from django.shortcuts import render
from rest_framework.views import APIView
from recipes.serializers import RecipeSerializer
from rest_framework import serializers
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status
from recipes.models import Recipe


class RecipeListCreate(APIView):
    def post(self,request):
        serializer_instance=RecipeSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

    def get(self,request):
        qs=Recipe.objects.all()
        serializer_instance=RecipeSerializer(qs,many=True)
        return Response(serializer_instance.data)


# class RecipeSearch(APIView):
#     def get(self,request):


class RecipeRetrieveUpdateDelete(APIView):

    #retrieve recipe
    def get(self,request,pk):
        qs=get_object_or_404(Recipe,id=pk)
        serializer_instance=RecipeSerializer(qs)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)

    #update recipe
    def put(self,request,pk):
        qs=get_object_or_404(Recipe,id=pk)
        serializer_instance=RecipeSerializer(instance=qs,data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

    #delete recipe
    # def delete(self,request,pk):
    #     qs=get_objects_or_404(Recipe,id=pk)
    #     qs.delete()
    #     return Response({"message":"deleted"})