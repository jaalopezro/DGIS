
from django.urls import path
from .views import ObtainPair, Refresh, MeView, MenuView

urlpatterns = [
    path("token/", ObtainPair.as_view(), name="token_obtain_pair"),
    path("token/refresh/", Refresh.as_view(), name="token_refresh"),
    path("me/", MeView.as_view(), name="me"),
    path("menu/", MenuView.as_view(), name="menu"),
]
