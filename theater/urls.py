from django.urls import path, include
from rest_framework import routers

from theater.views import ActorViewSet, GenreViewSet, PlayViewSet, TheatreHallViewSet, PerformanceViewSet, \
    ReservationViewSet

app_name = "theater"

router = routers.DefaultRouter()

router.register("actors", ActorViewSet)
router.register("genres", GenreViewSet)
router.register("plays", PlayViewSet)
router.register("theatre-halls", TheatreHallViewSet)
router.register("performances", PerformanceViewSet)
router.register("reservations", ReservationViewSet)



urlpatterns = [
    path("", include(router.urls)),
]
