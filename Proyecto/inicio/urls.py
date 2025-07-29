from django.urls import path
from . import views

app_name ='inicio'

urlpatterns = [
    path('', views.bienvenida, name='inicio'),  
]