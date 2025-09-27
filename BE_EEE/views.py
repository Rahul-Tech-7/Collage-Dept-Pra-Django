from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def dept(request):
    return HttpResponse("<h1>Nirmal is Mental</h1>")
