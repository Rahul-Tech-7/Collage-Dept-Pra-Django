"""
URL configuration for college project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
import BE_AIDS,BE_CIVIL,BE_CSE,BE_ECE,BE_EEE,BE_MECH,BE_ML

urlpatterns = [
    path('admin/', admin.site.urls),
    path('BE_AIDS/',include("BE_AIDS.urls")),
    path("BE_CIVIL/",include("BE_CIVIL.urls")),
    path("BE_CSE/",include("BE_CSE.urls")),
    path("BE_ECE/",include("BE_ECE.urls")),
    path("BE_EEE/",include("BE_EEE.urls")),
    path("BE_MECH/",include("BE_MECH.urls")),
    path("BE_ML/",include("BE_ML.urls")),
]
