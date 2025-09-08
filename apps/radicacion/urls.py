
from .views.solicitud import SolicitudViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"solicitud", SolicitudViewSet, basename="solicitud")

urlpatterns = router.urls