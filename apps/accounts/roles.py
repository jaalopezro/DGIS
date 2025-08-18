
from django.contrib.auth.models import Group

RADICADOR = "RADICADOR"
COORDINADOR = "COORDINADOR"
EJECUTOR = "EJECUTOR",
CALIDAD = "CALIDAD"

ALL = [RADICADOR, COORDINADOR, EJECUTOR, CALIDAD]

def ensure_roles():
    for name in ALL:
        Group.objects.get_or_create(name=name)
