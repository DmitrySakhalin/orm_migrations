from django.contrib import admin
from django.urls import path, include
from .views import students_list

urlpatterns = [
    path('', students_list, name='students_list'),
]
