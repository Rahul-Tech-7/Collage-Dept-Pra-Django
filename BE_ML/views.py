from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def dept(request):
    return HttpResponse("<h1>ML what is it ?</h1>")
