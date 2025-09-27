from django.urls import path
from BE_EEE.views import *
app_name="EEE"
urlpatterns = [
    path('dept/',dept,name='dept'),
]