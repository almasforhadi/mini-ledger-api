from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum

from .models import Customer
from .serializers import CustomerSerializer
from ledger.models import LedgerEntry


class CustomerViewSet(viewsets.ModelViewSet):
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        credit = LedgerEntry.objects.filter(
            customer_id=pk, type='credit'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        debit = LedgerEntry.objects.filter(
            customer_id=pk, type='debit'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_credit": credit,
            "total_debit": debit,
            "balance": credit - debit
        })
