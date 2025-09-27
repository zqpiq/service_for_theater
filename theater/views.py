from drf_yasg.utils import swagger_auto_schema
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

    @swagger_auto_schema(
        operation_description="Retrieve a list of all actors.",
        responses={200: ActorSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new actor (Admin only).",
        request_body=ActorSerializer,
        responses={201: ActorSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full actor details by ID.",
        responses={200: ActorSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing actor (Admin only).",
        request_body=ActorSerializer,
        responses={200: ActorSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update an actor (Admin only).",
        request_body=ActorSerializer,
        responses={200: ActorSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete an actor (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]

    @swagger_auto_schema(
        operation_description="Retrieve a list of all genres.",
        responses={200: GenreSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new genre (Admin only).",
        request_body=GenreSerializer,
        responses={201: GenreSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full genre details by ID.",
        responses={200: GenreSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing genre (Admin only).",
        request_body=GenreSerializer,
        responses={200: GenreSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a genre (Admin only).",
        request_body=GenreSerializer,
        responses={200: GenreSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a genre (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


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

    @swagger_auto_schema(
        operation_description="Retrieve a list of all plays.",
        responses={200: PlaySerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new play (Admin only).",
        request_body=PlayCreateSerializer,
        responses={201: PlaySerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full play details by ID.",
        responses={200: PlayDetailSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing play (Admin only).",
        request_body=PlayCreateSerializer,
        responses={200: PlaySerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a play (Admin only).",
        request_body=PlayCreateSerializer,
        responses={200: PlaySerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a play (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)



class TheatreHallViewSet(viewsets.ModelViewSet):
    queryset = TheatreHall.objects.all()
    serializer_class = TheatreHallSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (AllowAny,)
        else:
            permission_classes = (IsAdminUser,)
        return [permission() for permission in permission_classes]

    @swagger_auto_schema(
        operation_description="Retrieve a list of all theatre halls.",
        responses={200: TheatreHallSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new theatre hall (Admin only).",
        request_body=TheatreHallSerializer,
        responses={201: TheatreHallSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full theatre hall details by ID.",
        responses={200: TheatreHallSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing theatre hall (Admin only).",
        request_body=TheatreHallSerializer,
        responses={200: TheatreHallSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a theatre hall (Admin only).",
        request_body=TheatreHallSerializer,
        responses={200: TheatreHallSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a theatre hall (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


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

    @swagger_auto_schema(
        operation_description="Retrieve a list of all performances.",
        responses={200: PerformanceSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new performance (Admin only).",
        request_body=PerformanceCreateSerializer,
        responses={201: PerformanceDetailSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full performance details by ID.",
        responses={200: PerformanceDetailSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing performance (Admin only).",
        request_body=PerformanceCreateSerializer,
        responses={200: PerformanceDetailSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a performance (Admin only).",
        request_body=PerformanceCreateSerializer,
        responses={200: PerformanceDetailSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a performance (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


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

    @swagger_auto_schema(
        operation_description="Retrieve a list of all reservations for the authenticated user.",
        responses={200: ReservationSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new reservation (Authenticated users only).",
        request_body=ReservationCreateSerializer,
        responses={201: ReservationDetailSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full reservation details by ID.",
        responses={200: ReservationDetailSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing reservation (Authenticated users only).",
        request_body=ReservationCreateSerializer,
        responses={200: ReservationDetailSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a reservation (Authenticated users only).",
        request_body=ReservationCreateSerializer,
        responses={200: ReservationDetailSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a reservation (Authenticated users only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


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

    @swagger_auto_schema(
        operation_description="Retrieve a list of all tickets for the authenticated user.",
        responses={200: TicketSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Create a new ticket (Admin only).",
        request_body=TicketCreateSerializer,
        responses={201: TicketDetailSerializer()}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retrieve full ticket details by ID.",
        responses={200: TicketDetailSerializer()}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Update an existing ticket (Admin only).",
        request_body=TicketCreateSerializer,
        responses={200: TicketDetailSerializer()}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Partially update a ticket (Admin only).",
        request_body=TicketCreateSerializer,
        responses={200: TicketDetailSerializer()}
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Delete a ticket (Admin only).",
        responses={204: "No Content"}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
