from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.core.models import Cn2Predio, Cn2Terreno

@login_required
def index(request):
    predios = Cn2Predio.objects.select_related('tipo')[:50]
    context = {
        'predios': predios,
        'map_center': [4.6097, -74.0817] 
    }
    return render(request, 'visor/index.html', context)