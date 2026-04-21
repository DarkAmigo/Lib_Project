from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated
from datetime import date

from .models import Loan
from .serializers import LoanSerializer


class LoanViewSet(viewsets.ModelViewSet):
    serializer_class = LoanSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Loan.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['POST'])
    def return_book(self, request, pk=None):
        loan = self.get_object()

        if loan.returned_date:
            return Response({"error": "Already returned"}, status=400)

        loan.returned_date = date.today()
        loan.save()

        book = loan.book
        book.available_copies += 1
        book.save()

        return Response({"status": "book returned"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_loans_summary(request):
    """List only current user's loans"""
    loans = Loan.objects.filter(user=request.user)
    data = LoanSerializer(loans, many=True).data
    return Response(data)
