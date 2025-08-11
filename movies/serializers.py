from django.db.models import Avg
from rest_framework import serializers
from actors.serializers import ActorModelSerializer
from genres.serializers import GenreModelSerializer
from movies.models import Movie


class MovieModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'

    def validate_release_date(self, value):
        if value.year < 1970:
            raise serializers.ValidationError('Movies older than 1970 are not allowed.')
        return value

    def validate_resume(self, value):
        if len(value) > 1000:
            raise serializers.ValidationError('The synopsis is too long.')
        return value


class MovieListDetailSerializer(serializers.ModelSerializer):
    actors = ActorModelSerializer(many=True)
    genre = GenreModelSerializer()
    rating = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'title', 'rating', 'release_date', 'genre', 'resume', 'actors']

    def get_rating(self, obj):
        rating = obj.reviews.aggregate(Avg('stars'))['stars__avg']

        if rating:
            return round(rating, 1)

        return ('There is no review for the movie yet.')


class MovieStatsSerializer(serializers.Serializer):
    total_movies = serializers.IntegerField()
    movies_by_genre = serializers.ListField()
    total_reviews = serializers.IntegerField()
    average_stars = serializers.FloatField()
