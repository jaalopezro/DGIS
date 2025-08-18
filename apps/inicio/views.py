from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group

@login_required(login_url='/login/')
def dashboard(request):
    app_list = [
    {'name': 'Visor Catastral', 'url': 'visor:index', 'icon': 'bi-map'},
    ]
    return render(request, 'inicio/dashboard.html', {'app_list': app_list})