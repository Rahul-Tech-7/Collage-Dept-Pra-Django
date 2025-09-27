from django.urls import path
from BE_CIVIL.views import *
app_name="Civil"

urlpatterns = [
    path('dept/',dept,name='dept'),
]