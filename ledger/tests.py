from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken
from customers.models import Customer
from .models import LedgerEntry

class LedgerTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="ledgeruser",
            password="test1234"
        )

        # 🔑 JWT Token
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}'
        )

        self.customer = Customer.objects.create(
            user=self.user,
            name="Client A",
            phone="999"
        )

    def test_add_ledger_entry(self):
        data = {
            "customer": self.customer.id,
            "type": "credit",
            "amount": 500,
            "note": "Test credit",
            "entry_date": "2025-01-01"
        }

        response = self.client.post("/api/ledger/", data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(LedgerEntry.objects.count(), 1)
