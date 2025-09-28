import pathlib
import uuid

from django.contrib.auth import get_user_model
from django.db import models
from django.utils.text import slugify

User = get_user_model()


class Actor(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Genre(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Play(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    genres = models.ManyToManyField(Genre, related_name="plays")
    actors = models.ManyToManyField(Actor, related_name="plays")

    def __str__(self):
        return f"Title: {self.title}, description: {self.description[:30]}"


class TheatreHall(models.Model):
    name = models.CharField(max_length=255)
    rows = models.PositiveIntegerField()
    seats_in_row = models.PositiveIntegerField()

    @property
    def capacity(self):
        return self.rows * self.seats_in_row

    def __str__(self):
        return f"{self.name} ({self.rows} rows x {self.seats_in_row} seats)"


def filename_for_performance(instance: "Performance", filename: str) -> pathlib.Path:
    filename = (
                f"{slugify(instance.play.title)}--"
                f"{instance.theatre_hall.name}--"
                f"{uuid.uuid4()}"
               ) + pathlib.Path(filename).suffix
    return pathlib.Path("upload/products/") / pathlib.Path(filename)


class Performance(models.Model):
    play = models.ForeignKey(Play, on_delete=models.CASCADE)
    theatre_hall = models.ForeignKey(TheatreHall, on_delete=models.CASCADE)
    show_time = models.DateTimeField()
    image = models.ImageField(null=True, upload_to=filename_for_performance)

    class Meta:
        unique_together = ("theatre_hall", "show_time")

    def __str__(self):
        return f"{self.play}"


class Reservation(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return (
            f"Reservation by {self.user.username} at {self.created_at:%Y-%m-%d %H:%M}"
        )


class Ticket(models.Model):
    row = models.PositiveIntegerField()
    seat = models.PositiveIntegerField()
    performance = models.ForeignKey(
        Performance, on_delete=models.CASCADE, related_name="tickets"
    )
    reservation = models.ForeignKey(
        Reservation, on_delete=models.CASCADE, related_name="tickets"
    )

    class Meta:
        unique_together = ("row", "seat", "performance")

    def __str__(self):
        return f"Row: {self.row}; Seat: {self.seat}; Performance: {self.performance}"
