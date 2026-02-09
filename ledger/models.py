from django.db import models
from customers.models import Customer

class LedgerEntry(models.Model):
    TYPE = (
        ('credit','credit'),
        ('debit','debit')
    )

    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)
    type = models.CharField(max_length=10,choices=TYPE)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    note = models.TextField(blank=True, default='')
    entry_date = models.DateField()

    def __str__(self):
        return f"{self.get_type_display()} - {self.customer.name} - {self.amount}"

    class Meta:
        ordering = ['-entry_date']
