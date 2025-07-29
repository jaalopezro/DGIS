from django.urls import path
from . import views

app_name = 'visor'

urlpatterns = [
    path('', views.index, name='index'),
]