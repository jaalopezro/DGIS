from django.shortcuts import render
from django.utils import timezone
from django.contrib.auth.decorators import login_required

@login_required
def bienvenida(request):
    contexto = {
        'usuario': request.user,
        'fecha_actual': timezone.now().strftime('%d/%m/%Y'),
    }
    return render(request, 'inicio/bienvenida.html', contexto)
