from django.urls import path
from BE_ML.views import *
app_name="Ml"
urlpatterns = [
    path('dept/',dept,name='dept'),
]