from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from django.db import IntegrityError
from datetime import datetime, timezone
import tempfile
from PIL import Image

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
    PlayDetailSerializer,
    PlayCreateSerializer,
    PlayShortSerializer,
    TheatreHallSerializer,
    TheatreHallShortSerializer,
    PerformanceSerializer,
    PerformanceCreateSerializer,
    PerformanceShortSerializer,
    PerformanceDetailSerializer,
    ReservationSerializer,
    ReservationDetailSerializer,
    ReservationCreateSerializer,
    ReservationShortSerializer,
    TicketSerializer,
    TicketDetailSerializer,
    TicketCreateSerializer,
    TicketShortSerializer,
    TicketNestedCreateSerializer,
)

User = get_user_model()


class ActorModelTest(TestCase):
    def setUp(self):
        self.actor = Actor.objects.create(first_name="Tom", last_name="Hanks")

    def test_actor_creation(self):
        self.assertEqual(self.actor.first_name, "Tom")
        self.assertEqual(self.actor.last_name, "Hanks")
        self.assertTrue(isinstance(self.actor, Actor))

    def test_actor_str_method(self):
        self.assertEqual(str(self.actor), "Tom Hanks")

    def test_actor_fields_max_length(self):
        long_name = "a" * 51
        with self.assertRaises(Exception):
            Actor.objects.create(first_name=long_name, last_name="Test")

    def test_multiple_actors_creation(self):
        Actor.objects.create(first_name="Leonardo", last_name="DiCaprio")
        Actor.objects.create(first_name="Brad", last_name="Pitt")
        self.assertEqual(Actor.objects.count(), 3)


class GenreModelTest(TestCase):
    def setUp(self):
        self.genre = Genre.objects.create(name="Drama")

    def test_genre_creation(self):
        self.assertEqual(self.genre.name, "Drama")
        self.assertTrue(isinstance(self.genre, Genre))

    def test_genre_str_method(self):
        self.assertEqual(str(self.genre), "Drama")

    def test_genre_name_max_length(self):
        long_name = "a" * 51
        with self.assertRaises(Exception):
            Genre.objects.create(name=long_name)

    def test_multiple_genres_creation(self):
        Genre.objects.create(name="Comedy")
        Genre.objects.create(name="Horror")
        self.assertEqual(Genre.objects.count(), 3)


class PlayModelTest(TestCase):
    def setUp(self):
        self.actor = Actor.objects.create(first_name="Ian", last_name="McKellen")
        self.genre = Genre.objects.create(name="Tragedy")
        self.play = Play.objects.create(
            title="Hamlet",
            description="Shakespeare's tragedy about revenge and madness",
        )
        self.play.actors.add(self.actor)
        self.play.genres.add(self.genre)

    def test_play_creation(self):
        self.assertEqual(self.play.title, "Hamlet")
        self.assertIn("revenge", self.play.description)
        self.assertTrue(isinstance(self.play, Play))

    def test_play_str_method(self):
        expected = f"Title: Hamlet, description: {self.play.description[:30]}"
        self.assertEqual(str(self.play), expected)

    def test_play_many_to_many_actors(self):
        self.assertEqual(self.play.actors.count(), 1)
        self.assertIn(self.actor, self.play.actors.all())

    def test_play_many_to_many_genres(self):
        self.assertEqual(self.play.genres.count(), 1)
        self.assertIn(self.genre, self.play.genres.all())

    def test_play_without_description(self):
        play = Play.objects.create(title="Simple Play")
        self.assertIsNone(play.description)

    def test_play_title_max_length(self):
        long_title = "a" * 256
        with self.assertRaises(Exception):
            Play.objects.create(title=long_title)


class TheatreHallModelTest(TestCase):
    def setUp(self):
        self.hall = TheatreHall.objects.create(
            name="Main Hall", rows=10, seats_in_row=20
        )

    def test_theatre_hall_creation(self):
        self.assertEqual(self.hall.name, "Main Hall")
        self.assertEqual(self.hall.rows, 10)
        self.assertEqual(self.hall.seats_in_row, 20)

    def test_theatre_hall_capacity_property(self):
        self.assertEqual(self.hall.capacity, 200)

    def test_theatre_hall_str_method(self):
        expected = "Main Hall (10 rows x 20 seats)"
        self.assertEqual(str(self.hall), expected)

    def test_theatre_hall_positive_integers(self):
        with self.assertRaises(Exception):
            TheatreHall.objects.create(name="Invalid Hall", rows=-1, seats_in_row=10)

    def test_different_capacity_calculations(self):
        small_hall = TheatreHall.objects.create(name="Small", rows=5, seats_in_row=8)
        large_hall = TheatreHall.objects.create(name="Large", rows=25, seats_in_row=30)
        self.assertEqual(small_hall.capacity, 40)
        self.assertEqual(large_hall.capacity, 750)


class PerformanceModelTest(TestCase):
    def setUp(self):
        self.play = Play.objects.create(title="Macbeth", description="Scottish play")
        self.hall = TheatreHall.objects.create(name="Stage 1", rows=8, seats_in_row=12)
        self.performance = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2025, 12, 25, 19, 30, tzinfo=timezone.utc),
        )

    def test_performance_creation(self):
        self.assertEqual(self.performance.play, self.play)
        self.assertEqual(self.performance.theatre_hall, self.hall)
        self.assertIsInstance(self.performance.show_time, datetime)

    def test_performance_str_method(self):
        self.assertEqual(str(self.performance), str(self.play))

    def test_performance_unique_constraint(self):
        with self.assertRaises(IntegrityError):
            Performance.objects.create(
                play=self.play,
                theatre_hall=self.hall,
                show_time=datetime(2025, 12, 25, 19, 30, tzinfo=timezone.utc),
            )

    def test_performance_different_times_same_hall(self):
        performance2 = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2025, 12, 26, 19, 30, tzinfo=timezone.utc),
        )
        self.assertEqual(Performance.objects.count(), 2)

    def test_performance_same_time_different_hall(self):
        hall2 = TheatreHall.objects.create(name="Stage 2", rows=5, seats_in_row=10)
        performance2 = Performance.objects.create(
            play=self.play,
            theatre_hall=hall2,
            show_time=datetime(2025, 12, 25, 19, 30, tzinfo=timezone.utc),
        )
        self.assertEqual(Performance.objects.count(), 2)


class ReservationModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("test@test.com", "password")
        self.reservation = Reservation.objects.create(user=self.user)

    def test_reservation_creation(self):
        self.assertEqual(self.reservation.user, self.user)
        self.assertIsNotNone(self.reservation.created_at)

    def test_reservation_str_method(self):
        expected = f"Reservation by {self.user.email} at {self.reservation.created_at:%Y-%m-%d %H:%M}"
        self.assertEqual(str(self.reservation), expected)

    def test_reservation_auto_timestamp(self):
        reservation2 = Reservation.objects.create(user=self.user)
        self.assertIsNotNone(reservation2.created_at)
        self.assertNotEqual(self.reservation.created_at, reservation2.created_at)

    def test_multiple_reservations_per_user(self):
        Reservation.objects.create(user=self.user)
        Reservation.objects.create(user=self.user)
        self.assertEqual(Reservation.objects.filter(user=self.user).count(), 3)


class TicketModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("test@test.com", "password")
        self.play = Play.objects.create(
            title="Romeo and Juliet", description="Love story"
        )
        self.hall = TheatreHall.objects.create(
            name="Main Stage", rows=10, seats_in_row=15
        )
        self.performance = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2025, 12, 31, 20, 0, tzinfo=timezone.utc),
        )
        self.reservation = Reservation.objects.create(user=self.user)
        self.ticket = Ticket.objects.create(
            row=5, seat=10, performance=self.performance, reservation=self.reservation
        )

    def test_ticket_creation(self):
        self.assertEqual(self.ticket.row, 5)
        self.assertEqual(self.ticket.seat, 10)
        self.assertEqual(self.ticket.performance, self.performance)
        self.assertEqual(self.ticket.reservation, self.reservation)

    def test_ticket_str_method(self):
        expected = f"Row: 5; Seat: 10; Performance: {self.performance}"
        self.assertEqual(str(self.ticket), expected)

    def test_ticket_unique_constraint(self):
        with self.assertRaises(IntegrityError):
            Ticket.objects.create(
                row=5,
                seat=10,
                performance=self.performance,
                reservation=self.reservation,
            )

    def test_ticket_different_seats_allowed(self):
        ticket2 = Ticket.objects.create(
            row=5, seat=11, performance=self.performance, reservation=self.reservation
        )
        self.assertEqual(Ticket.objects.count(), 2)

    def test_ticket_same_seat_different_performance(self):
        performance2 = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2026, 1, 1, 20, 0, tzinfo=timezone.utc),
        )
        ticket2 = Ticket.objects.create(
            row=5, seat=10, performance=performance2, reservation=self.reservation
        )
        self.assertEqual(Ticket.objects.count(), 2)


class ActorSerializerTest(TestCase):
    def setUp(self):
        self.actor = Actor.objects.create(first_name="Johnny", last_name="Depp")
        self.serializer = ActorSerializer(instance=self.actor)

    def test_actor_serializer_fields(self):
        data = self.serializer.data
        self.assertEqual(set(data.keys()), {"id", "first_name", "last_name"})

    def test_actor_serializer_field_content(self):
        data = self.serializer.data
        self.assertEqual(data["first_name"], "Johnny")
        self.assertEqual(data["last_name"], "Depp")
        self.assertEqual(data["id"], self.actor.id)


class GenreSerializerTest(TestCase):
    def setUp(self):
        self.genre = Genre.objects.create(name="Science Fiction")
        self.serializer = GenreSerializer(instance=self.genre)

    def test_genre_serializer_fields(self):
        data = self.serializer.data
        self.assertEqual(set(data.keys()), {"id", "name"})

    def test_genre_serializer_field_content(self):
        data = self.serializer.data
        self.assertEqual(data["name"], "Science Fiction")
        self.assertEqual(data["id"], self.genre.id)


class PlaySerializerTest(TestCase):
    def setUp(self):
        self.actor = Actor.objects.create(first_name="Daniel", last_name="Craig")
        self.genre = Genre.objects.create(name="Action")
        self.play = Play.objects.create(
            title="Casino Royale",
            description="A thrilling James Bond adventure story about espionage and action",
        )
        self.play.actors.add(self.actor)
        self.play.genres.add(self.genre)

    def test_play_serializer_fields(self):
        serializer = PlaySerializer(instance=self.play)
        data = serializer.data
        self.assertEqual(
            set(data.keys()), {"id", "title", "description", "genres", "actors"}
        )

    def test_play_serializer_string_related_fields(self):
        serializer = PlaySerializer(instance=self.play)
        data = serializer.data
        self.assertEqual(data["genres"], ["Action"])
        self.assertEqual(data["actors"], ["Daniel Craig"])

    def test_play_detail_serializer_nested_objects(self):
        serializer = PlayDetailSerializer(instance=self.play)
        data = serializer.data
        self.assertIsInstance(data["genres"][0], dict)
        self.assertIsInstance(data["actors"][0], dict)
        self.assertEqual(data["actors"][0]["first_name"], "Daniel")

    def test_play_short_serializer_description_truncation(self):
        serializer = PlayShortSerializer(instance=self.play)
        data = serializer.data
        self.assertTrue(data["description"].endswith("..."))
        self.assertEqual(len(data["description"]), 33)

    def test_play_create_serializer_fields(self):
        data = {
            "title": "New Play",
            "description": "New description",
            "genres": [self.genre.id],
            "actors": [self.actor.id],
        }
        serializer = PlayCreateSerializer(data=data)
        self.assertTrue(serializer.is_valid())


class TheatreHallSerializerTest(TestCase):
    def setUp(self):
        self.hall = TheatreHall.objects.create(
            name="Royal Theatre", rows=15, seats_in_row=25
        )

    def test_theatre_hall_serializer_fields(self):
        serializer = TheatreHallSerializer(instance=self.hall)
        data = serializer.data
        self.assertEqual(
            set(data.keys()), {"id", "name", "rows", "seats_in_row", "capacity"}
        )

    def test_theatre_hall_serializer_capacity(self):
        serializer = TheatreHallSerializer(instance=self.hall)
        data = serializer.data
        self.assertEqual(data["capacity"], 375)

    def test_theatre_hall_short_serializer_fields(self):
        serializer = TheatreHallShortSerializer(instance=self.hall)
        data = serializer.data
        self.assertEqual(set(data.keys()), {"name", "capacity"})


class PerformanceSerializerTest(TestCase):
    def setUp(self):
        self.play = Play.objects.create(
            title="The Matrix", description="Virtual reality action"
        )
        self.hall = TheatreHall.objects.create(
            name="Cinema Hall", rows=12, seats_in_row=20
        )
        self.performance = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2025, 12, 15, 21, 0, tzinfo=timezone.utc),
        )

    def test_performance_serializer_fields(self):
        serializer = PerformanceSerializer(instance=self.performance)
        data = serializer.data
        self.assertEqual(
            set(data.keys()), {"id", "play", "theatre_hall", "show_time", "image"}
        )

    def test_performance_serializer_nested_objects(self):
        serializer = PerformanceSerializer(instance=self.performance)
        data = serializer.data
        self.assertIsInstance(data["play"], dict)
        self.assertIsInstance(data["theatre_hall"], dict)
        self.assertEqual(data["play"]["title"], "The Matrix")

    def test_performance_create_serializer(self):
        data = {
            "play": self.play.id,
            "theatre_hall": self.hall.id,
            "show_time": "2025-12-20T19:00:00Z",
        }
        serializer = PerformanceCreateSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_performance_detail_serializer_reserved_tickets(self):
        user = User.objects.create_user("user@test.com", "password")
        reservation = Reservation.objects.create(user=user)
        Ticket.objects.create(
            row=1, seat=1, performance=self.performance, reservation=reservation
        )
        serializer = PerformanceDetailSerializer(instance=self.performance)
        data = serializer.data
        self.assertIn("reserved_tickets", data)
        self.assertEqual(len(data["reserved_tickets"]), 1)

    def test_performance_short_serializer_fields(self):
        serializer = PerformanceShortSerializer(instance=self.performance)
        data = serializer.data
        self.assertEqual(set(data.keys()), {"theatre_hall", "show_time"})


class ReservationSerializerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("customer@test.com", "password")
        self.reservation = Reservation.objects.create(user=self.user)

    def test_reservation_serializer_fields(self):
        serializer = ReservationSerializer(instance=self.reservation)
        data = serializer.data
        self.assertEqual(set(data.keys()), {"id", "created_at", "user", "tickets"})

    def test_reservation_serializer_user_field(self):
        serializer = ReservationSerializer(instance=self.reservation)
        data = serializer.data
        self.assertEqual(data["user"], "customer@test.com")

    def test_reservation_create_serializer_validation(self):
        play = Play.objects.create(title="Test Play", description="Test")
        hall = TheatreHall.objects.create(name="Test Hall", rows=5, seats_in_row=5)
        performance = Performance.objects.create(
            play=play,
            theatre_hall=hall,
            show_time=datetime(2025, 12, 25, 19, 0, tzinfo=timezone.utc),
        )
        data = {
            "tickets": [
                {"row": 1, "seat": 1, "performance": performance.id},
                {"row": 1, "seat": 2, "performance": performance.id},
            ]
        }

        class MockRequest:
            def __init__(self, user):
                self.user = user

        serializer = ReservationCreateSerializer(
            data=data, context={"request": MockRequest(self.user)}
        )
        self.assertTrue(serializer.is_valid())

    def test_reservation_create_serializer_empty_tickets_invalid(self):
        data = {"tickets": []}
        serializer = ReservationCreateSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    def test_reservation_short_serializer_fields(self):
        serializer = ReservationShortSerializer(instance=self.reservation)
        data = serializer.data
        self.assertEqual(set(data.keys()), {"created_at", "user"})


class TicketSerializerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ticketuser@test.com", "password")
        self.play = Play.objects.create(
            title="Ticket Play", description="For ticket testing"
        )
        self.hall = TheatreHall.objects.create(
            name="Ticket Hall", rows=8, seats_in_row=10
        )
        self.performance = Performance.objects.create(
            play=self.play,
            theatre_hall=self.hall,
            show_time=datetime(2025, 12, 28, 18, 30, tzinfo=timezone.utc),
        )
        self.reservation = Reservation.objects.create(user=self.user)
        self.ticket = Ticket.objects.create(
            row=3, seat=7, performance=self.performance, reservation=self.reservation
        )

    def test_ticket_short_serializer_fields(self):
        serializer = TicketShortSerializer(instance=self.ticket)
        data = serializer.data
        self.assertEqual(set(data.keys()), {"row", "seat"})

    def test_ticket_create_serializer_validation_success(self):
        data = {
            "row": 4,
            "seat": 8,
            "performance": self.performance.id,
            "reservation": self.reservation.id,
        }
        serializer = TicketCreateSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_ticket_nested_create_serializer_fields(self):
        data = {"row": 5, "seat": 9, "performance": self.performance.id}
        serializer = TicketNestedCreateSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        expected_fields = {"row", "seat", "performance"}
        self.assertEqual(set(serializer.validated_data.keys()), expected_fields)

    def test_reservation_create_with_tickets_integration(self):
        data = {
            "tickets": [
                {"row": 6, "seat": 1, "performance": self.performance.id},
                {"row": 6, "seat": 2, "performance": self.performance.id},
            ]
        }

        class MockRequest:
            def __init__(self, user):
                self.user = user

        serializer = ReservationCreateSerializer(
            data=data, context={"request": MockRequest(self.user)}
        )
        self.assertTrue(serializer.is_valid())
        reservation = serializer.save()
        self.assertEqual(reservation.tickets.count(), 2)
        self.assertEqual(reservation.user, self.user)
        tickets = reservation.tickets.all()
        self.assertEqual(tickets[0].row, 6)
        self.assertEqual(tickets[0].seat, 1)
        self.assertEqual(tickets[1].seat, 2)
