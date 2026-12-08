from django.shortcuts import render
from app.models import Book,BookIssue
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import BookSerializer,BookIssueSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
# Create your views here.

#APIView For Book
class BookListCreate(APIView):
    def get(self, request):
        b=Book.objects.all()
        serializer_instance=BookSerializer(b,many=True)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)

    def post(self, request):
        serializer_instance=BookSerializer(data=request.data)  # title,description,completed
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)


#APIView For BookIssue
class BookIssueListCreate(APIView):

    def get(self, request):
        b=BookIssue.objects.all()
        serializer_instance=BookIssueSerializer(b,many=True)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)

    def post(self, request):
        serializer_instance=BookIssueSerializer(data=request.data)  # title,description,completed
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)



class BookReturn(APIView):
    def patch(self,request,pk):
        e=get_object_or_404(Book,id=pk)
        serializer_instance=BookIssueSerializer(instance=e,data=request.data,partial=True)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)