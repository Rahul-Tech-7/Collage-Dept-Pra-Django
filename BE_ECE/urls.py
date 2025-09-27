from django.urls import path
from BE_ECE.views import *
app_name="Ecs"
urlpatterns = [
    path('dept/',dept,name='dept'),
]