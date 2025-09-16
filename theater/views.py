from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated

from theater.models import (
    Actor,
    Genre,
    Play,
    TheatreHall,
    Performance,
    Reservation,
    Ticket,
)
from theater.serializers import (
    ActorSerializer,
    GenreSerializer,
    PlaySerializer,
    PerformanceSerializer,
    TheatreHallSerializer,
    ReservationSerializer,
    TicketSerializer,
    PlayCreateSerializer,
    PerformanceDetailSerializer,
    PerformanceCreateSerializer,
    ReservationCreateSerializer,
    ReservationDetailSerializer,
    TicketDetailSerializer,
    TicketCreateSerializer,
    PlayDetailSerializer,
)


class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]


class PlayViewSet(viewsets.ModelViewSet):
    queryset = Play.objects

    def get_serializer_class(self):
        if self.action == "list":
            return PlaySerializer
        elif self.action == "retrieve":
            return PlayDetailSerializer
        return PlayCreateSerializer

    def get_queryset(self):
        if self.action in ("list", "retrieve"):
            return self.queryset.prefetch_related("genres", "actors")
        return self.queryset.all()

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]


class TheatreHallViewSet(viewsets.ModelViewSet):
    queryset = TheatreHall.objects.all()
    serializer_class = TheatreHallSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]


class PerformanceViewSet(viewsets.ModelViewSet):
    queryset = Performance.objects

    def get_serializer_class(self):
        if self.action == "list":
            return PerformanceSerializer
        elif self.action == "create":
            return PerformanceCreateSerializer
        return PerformanceDetailSerializer

    def get_queryset(self):
        if self.action in ("list", "retrieve"):
            return self.queryset.select_related(
                "play", "theatre_hall"
            ).prefetch_related("play__actors", "play__genres")
        return self.queryset.all()

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects

    def get_serializer_class(self):
        if self.action == "list":
            return ReservationSerializer
        elif self.action == "create":
            return ReservationCreateSerializer
        return ReservationDetailSerializer

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return Reservation.objects.none()

        if self.request.user.is_superuser:
            queryset = self.queryset
        else:
            queryset = self.queryset.filter(user=self.request.user)

        if self.action in ("list", "retrieve"):
            return queryset.select_related("user").prefetch_related(
                "tickets",
                "tickets__performance",
                "tickets__performance__play",
                "tickets__performance__play__actors",
                "tickets__performance__play__genres",
            )
        return queryset

    def perform_create(self, serializer):
        if not self.request.user.is_authenticated:
            raise PermissionDenied("Authentication required to create a reservation.")
        serializer.save(user=self.request.user)

    def get_permissions(self):
        if self.action in ("create",):
            permission_classes = (IsAuthenticated,)
        else:
            permission_classes = (IsAuthenticated,)
        return [permission() for permission in permission_classes]


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects

    def get_serializer_class(self):
        if self.action == "list":
            return TicketSerializer
        elif self.action == "retrieve":
            return TicketDetailSerializer
        return TicketCreateSerializer

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return Ticket.objects.none()

        if self.request.user.is_superuser:
            queryset = self.queryset
        else:
            queryset = self.queryset.filter(reservation__user=self.request.user)

        if self.action in ("list", "retrieve"):
            return queryset.select_related(
                "performance",
                "performance__play",
                "performance__theatre_hall",
                "reservation",
                "reservation__user",
            ).prefetch_related("performance__play__actors", "performance__play__genres")
        return queryset

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy"):
            permission_classes = (IsAdminUser,)
        else:
            permission_classes = (IsAuthenticated,)
        return [permission() for permission in permission_classes]
