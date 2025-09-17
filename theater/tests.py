from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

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
    TheatreHallSerializer,
    PerformanceSerializer,
    PerformanceDetailSerializer,
    ReservationSerializer,
    ReservationDetailSerializer,
    TicketSerializer,
)

User = get_user_model()


class ActorViewSetTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.actor = Actor.objects.create(first_name="Tom", last_name="Hanks")
        self.url_list = reverse("theater:actor-list")
        self.url_detail = reverse("theater:actor-detail", args=[self.actor.id])
        self.admin = User.objects.create_superuser("admin", "admin@test.com", "pass")

    def test_actor_list(self):
        res = self.client.get(self.url_list)
        serializer = ActorSerializer(Actor.objects.all(), many=True)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))

    def test_actor_create_requires_admin(self):
        self.client.force_authenticate(self.admin)
        res = self.client.post(
            self.url_list, {"first_name": "Brad", "last_name": "Pitt"}
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)


class GenreViewSetTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.genre = Genre.objects.create(name="Drama")
        self.url_list = reverse("theater:genre-list")
        self.url_detail = reverse("theater:genre-detail", args=[self.genre.id])
        self.admin = User.objects.create_superuser("admin2", "admin2@test.com", "pass")

    def test_genre_retrieve(self):
        res = self.client.get(self.url_detail)
        serializer = GenreSerializer(self.genre)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data, serializer.data)

    def test_genre_create_admin_only(self):
        self.client.force_authenticate(self.admin)
        res = self.client.post(self.url_list, {"name": "Comedy"})
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)


class PlayViewSetTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.play = Play.objects.create(title="Hamlet", description="Tragedy")
        self.url_list = reverse("theater:play-list")
        self.url_detail = reverse("theater:play-detail", args=[self.play.id])
        self.admin = User.objects.create_superuser("admin3", "admin3@test.com", "pass")

    def test_play_list(self):
        res = self.client.get(self.url_list)
        serializer = PlaySerializer(Play.objects.all(), many=True)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))

    def test_play_retrieve_detail(self):
        res = self.client.get(self.url_detail)
        serializer = PlayDetailSerializer(self.play)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["id"], serializer.data["id"])


class TheatreHallViewSetTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.hall = TheatreHall.objects.create(name="Main", rows=2, seats_in_row=3)
        # правильный reverse
        self.url_list = reverse("theater:theatrehall-list")
        self.url_detail = reverse("theater:theatrehall-detail", args=[self.hall.id])
        self.admin = User.objects.create_superuser("admin4", "admin4@test.com", "pass")

    def test_theatrehall_list(self):
        res = self.client.get(self.url_list)
        serializer = TheatreHallSerializer(TheatreHall.objects.all(), many=True)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))

    def test_theatrehall_retrieve(self):
        res = self.client.get(self.url_detail)
        serializer = TheatreHallSerializer(self.hall)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data, serializer.data)


class PerformanceViewSetTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.hall = TheatreHall.objects.create(name="Hall", rows=2, seats_in_row=2)
        self.play = Play.objects.create(title="Macbeth", description="Dark")
        self.performance = Performance.objects.create(
            play=self.play, theatre_hall=self.hall, show_time="2025-12-12T12:00:00Z"
        )
        self.url_list = reverse("theater:performance-list")
        self.url_detail = reverse(
            "theater:performance-detail", args=[self.performance.id]
        )

    def test_performance_list(self):
        res = self.client.get(self.url_list)
        serializer = PerformanceSerializer(Performance.objects.all(), many=True)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))

    def test_performance_detail(self):
        res = self.client.get(self.url_detail)
        serializer = PerformanceDetailSerializer(self.performance)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["id"], serializer.data["id"])


class ReservationTicketTest(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.user = User.objects.create_user("user@test.com", "pass")
        self.client.force_authenticate(self.user)

        self.play = Play.objects.create(title="King Lear", description="Drama")
        self.hall = TheatreHall.objects.create(name="Small", rows=2, seats_in_row=2)
        self.performance = Performance.objects.create(
            play=self.play, theatre_hall=self.hall, show_time="2025-12-12T12:00:00Z"
        )
        self.reservation = Reservation.objects.create(user=self.user)
        self.ticket = Ticket.objects.create(
            row=1, seat=1, performance=self.performance, reservation=self.reservation
        )
        self.url_reservation_list = reverse("theater:reservation-list")
        self.url_reservation_detail = reverse(
            "theater:reservation-detail", args=[self.reservation.id]
        )
        self.url_ticket_list = reverse("theater:ticket-list")

    def test_reservation_list_for_user(self):
        res = self.client.get(self.url_reservation_list)
        serializer = ReservationSerializer(
            Reservation.objects.filter(user=self.user), many=True
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))

    def test_reservation_detail(self):
        res = self.client.get(self.url_reservation_detail)
        serializer = ReservationDetailSerializer(self.reservation)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["id"], serializer.data["id"])

    def test_ticket_list_for_user(self):
        res = self.client.get(self.url_ticket_list)
        serializer = TicketSerializer(
            Ticket.objects.filter(reservation__user=self.user), many=True
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["results"], serializer.data)
        self.assertEqual(res.data["count"], len(serializer.data))
