from rest_framework import serializers
from .models import LedgerEntry

class LedgerSerializer(serializers.ModelSerializer):
    class Meta:
        model = LedgerEntry
        fields = '__all__'
