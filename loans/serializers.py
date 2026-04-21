from rest_framework import serializers
from .models import Loan


class LoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loan
        fields = '__all__'
        read_only_fields = ['user']

    def create(self, validated_data):
        book = validated_data['book']

        if book.available_copies <= 0:
            raise serializers.ValidationError("No copies available")

        loan = Loan.objects.create(**validated_data)

        book.available_copies -= 1
        book.save()

        return loan
