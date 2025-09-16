from rest_framework import serializers

from theater.models import Actor, Genre, Play, TheatreHall, Performance, Reservation, Ticket
from user.serializers import UserDetailSerializer


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ("id", "first_name", "last_name")


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ("id", "name")


class PlaySerializer(serializers.ModelSerializer):
    genres = serializers.StringRelatedField(many=True, read_only=True)
    actors = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Play
        fields = ("id", "title", "description", "genres", "actors")


class PlayDetailSerializer(PlaySerializer):
    genres = GenreSerializer(many=True)
    actors = ActorSerializer(many=True)


class PlayCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Play
        fields = ("id", "title", "description", "genres", "actors")


class PlayShortSerializer(PlaySerializer):
    description = serializers.SerializerMethodField()

    class Meta:
        model = Play
        fields = ("title", "description")

    def get_description(self, obj):
        return obj.description[:30] + "..."


class TheatreHallSerializer(serializers.ModelSerializer):
    class Meta:
        model = TheatreHall
        fields = ("id", "name", "rows", "seats_in_row", "capacity")


class TheatreHallShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = TheatreHall
        fields = ("name", "capacity")


class PerformanceSerializer(serializers.ModelSerializer):
    play = PlayShortSerializer()
    theatre_hall = TheatreHallShortSerializer()

    class Meta:
        model = Performance
        fields = ("id", "play", "theatre_hall", "show_time")


class PerformanceDetailSerializer(serializers.ModelSerializer):
    play = PlaySerializer()
    theatre_hall = TheatreHallSerializer()

    class Meta:
        model = Performance
        fields = ("id", "play", "theatre_hall", "show_time")


class PerformanceCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Performance
        fields = ("id", "play", "theatre_hall", "show_time")


class PerformanceShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Performance
        fields = ("theatre_hall", "show_time")


class ReservationSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source="user.username", read_only=True)
    class Meta:
        model = Reservation
        fields = ("id", "created_at", "user", "tickets")


class ReservationDetailSerializer(ReservationSerializer):
    user = UserDetailSerializer()
    tickets = serializers.StringRelatedField(many=True)


class ReservationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ("id", "created_at", "user")


class ReservationShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ("created_at", "user")


class TicketDetailSerializer(serializers.ModelSerializer):
    performance = PerformanceDetailSerializer()
    reservation = ReservationDetailSerializer()
    class Meta:
        model = Ticket
        fields = ("id", "row", "seat", "performance", "reservation")


class TicketSerializer(TicketDetailSerializer):
    performance = PerformanceShortSerializer()
    reservation = ReservationShortSerializer()


class TicketCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ("id", "row", "seat", "performance", "reservation")
