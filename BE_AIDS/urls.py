from django.urls import path
from BE_AIDS.views import dept
app_name="ai"

urlpatterns=[
    path('dept/',dept,name='dept'),
]