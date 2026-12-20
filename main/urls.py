from django.urls import path
from . import views

urlpatterns = [
    path('', views.skaters_list, name='skaters_list'),
]