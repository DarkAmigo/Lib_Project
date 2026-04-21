from rest_framework import serializers
from .models import Author, Book
from review.serializers import ReviewSerializer
from django.db.models import Avg

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = '__all__'

    def validate_year(self, value):
        if value > 2026:
            raise serializers.ValidationError(
                "Year cannot be in the future"
            )
        return value
    
    def get_avg_rating(self, obj):
        return obj.reviews.aggregate(avg=Avg('rating'))['avg']
