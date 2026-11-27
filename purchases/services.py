from decimal import Decimal

from django.db import transaction

from .models import Purchase


@transaction.atomic
def receive_purchase(purchase):
    """
    Mark a purchase as received and increase medicine stock.

    The stock update is performed only once.
    """

    if purchase.stock_applied:
        return purchase

    if purchase.status != 'received':
        raise ValueError(
            'Only received purchases can update stock.'
        )

    items = purchase.items.select_related('medicine')

    if not items.exists():
        raise ValueError(
            'Cannot receive a purchase without items.'
        )

    calculated_total = Decimal('0')

    for item in items:
        item.total_price = (
            item.quantity * item.unit_price
        )

        item.save(
            update_fields=['total_price']
        )

        calculated_total += item.total_price

        medicine = item.medicine
        medicine.stock_quantity += item.quantity

        medicine.save(
            update_fields=['stock_quantity', 'updated_at']
        )

    purchase.total_amount = calculated_total
    purchase.stock_applied = True

    purchase.save(
        update_fields=[
            'total_amount',
            'stock_applied',
            'updated_at',
        ]
    )

    return purchase