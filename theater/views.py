from rest_framework import viewsets

from theater.models import Actor, Genre, Play, TheatreHall, Performance, Reservation, Ticket
from theater.serializers import ActorSerializer, GenreSerializer, PlaySerializer, PerformanceSerializer, \
    TheatreHallSerializer, ReservationSerializer, TicketSerializer, PlayCreateSerializer, PerformanceDetailSerializer, \
    PerformanceCreateSerializer, ReservationCreateSerializer, ReservationDetailSerializer, TicketDetailSerializer, \
    TicketCreateSerializer, PlayDetailSerializer


class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class PlayViewSet(viewsets.ModelViewSet):
    queryset = Play.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return PlaySerializer
        elif self.action == "retrieve":
            return PlayDetailSerializer
        return PlayCreateSerializer


class TheatreHallViewSet(viewsets.ModelViewSet):
    queryset = TheatreHall.objects.all()
    serializer_class = TheatreHallSerializer


class PerformanceViewSet(viewsets.ModelViewSet):
    queryset = Performance.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return PerformanceSerializer
        elif self.action == "create":
            return PerformanceCreateSerializer
        return PerformanceDetailSerializer


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return ReservationSerializer
        elif self.action == "create":
            return ReservationCreateSerializer
        return ReservationDetailSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return TicketSerializer
        elif self.action == "retrieve":
            return TicketDetailSerializer
        return TicketCreateSerializer
