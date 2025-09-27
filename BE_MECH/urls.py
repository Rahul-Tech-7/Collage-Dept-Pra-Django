from django.urls import path
from BE_MECH.views import *
app_name="mech"
urlpatterns = [
    path('dept/',dept,name='dept'),
]