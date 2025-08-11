from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from movies.models import Movie


class Review(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.PROTECT,
        related_name='reviews'
    )
    stars = models.IntegerField(
        validators=[
            MinValueValidator(1, 'Movies can only be rated from 1 to 5 stars.'),
            MaxValueValidator(5, 'Movies can only be rated from 1 to 5 stars.')
        ]
    )
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.movie.title
