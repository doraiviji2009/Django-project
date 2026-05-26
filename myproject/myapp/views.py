

from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import Response
from rest_framework.decorators import api_view
from rest_framework import viewsets

from .serializer import student_DRFSerializer
# Create your views here.
from .models import Student, User, student_DRF
def home(request):
    return HttpResponse("Welcome to the home page of my Django app!")

# student_DRF.objects.create(name='John Doe', age=20, course='Computer Science')
# def home(request):
#     students = student_DRF.objects.all()
#     return render(request, 'home.html', {'students': students})

# @api_view(['GET'])
# def student_api(request):
#     data = student_DRF.objects.all()
#     serializer = student_DRFSerializer(data, many=True)
#     return Response({
#         'students': serializer.data
#     })

class StudentViewSet(viewsets.ModelViewSet):
    queryset = student_DRF.objects.all()
    serializer_class = student_DRFSerializer
    