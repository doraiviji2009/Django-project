from django.shortcuts import render
from django.http import HttpResponse

def about(request):
    return HttpResponse("This is the about page of my Django app!")

# Create your views here.
