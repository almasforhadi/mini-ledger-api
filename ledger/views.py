from rest_framework.permissions import IsAuthenticated
from customers.models import Customer
from ledger.serializers import LedgerSerializer
from ledger.models import LedgerEntry
from rest_framework import viewsets



class LedgerViewSet(viewsets.ModelViewSet):
    serializer_class = LedgerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = LedgerEntry.objects.filter(
            customer__user=self.request.user
        )

        customer = self.request.query_params.get('customer')
        start = self.request.query_params.get('start')
        end = self.request.query_params.get('end')
        type_ = self.request.query_params.get('type')

        if customer:
            qs = qs.filter(customer_id=customer)
        if start and end:
            qs = qs.filter(entry_date__range=[start,end])
        if type_:
            qs = qs.filter(type=type_)

        return qs
