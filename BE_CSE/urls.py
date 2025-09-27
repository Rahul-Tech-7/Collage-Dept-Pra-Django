from django.urls import path
from BE_CSE.views import *
app_name="Cs"
urlpatterns = [
    path('dept/',dept,name='dept'),
]