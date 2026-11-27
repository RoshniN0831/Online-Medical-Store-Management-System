from decimal import Decimal

from django.db import transaction

from .models import Sale


@transaction.atomic
def complete_sale(sale):
    """
    Complete a sale, calculate totals and reduce medicine stock.

    The stock update is performed only once.
    """

    if sale.stock_applied:
        return sale

    if sale.status != 'completed':
        raise ValueError(
            'Only completed sales can update stock.'
        )

    items = sale.items.select_related('medicine')

    if not items.exists():
        raise ValueError(
            'Cannot complete a sale without items.'
        )

    subtotal = Decimal('0')

    # First calculate and validate everything.
    for item in items:
        if item.quantity <= 0:
            raise ValueError(
                'Sale quantity must be greater than zero.'
            )

        medicine = item.medicine

        if item.quantity > medicine.stock_quantity:
            raise ValueError(
                f'Insufficient stock for {medicine.name}. '
                f'Available: {medicine.stock_quantity}, '
                f'Requested: {item.quantity}.'
            )

        item.unit_price = medicine.selling_price

        item.total_price = (
            item.quantity * item.unit_price
        )

        subtotal += item.total_price

    discount = sale.discount or Decimal('0')
    tax = sale.tax or Decimal('0')

    if discount < 0:
        raise ValueError(
            'Discount cannot be negative.'
        )

    if tax < 0:
        raise ValueError(
            'Tax cannot be negative.'
        )

    if discount > subtotal:
        raise ValueError(
            'Discount cannot be greater than subtotal.'
        )

    grand_total = subtotal - discount + tax

    # Now save items and reduce stock.
    for item in items:
        item.save(
            update_fields=[
                'unit_price',
                'total_price',
            ]
        )

        medicine = item.medicine

        medicine.stock_quantity -= item.quantity

        medicine.save(
            update_fields=[
                'stock_quantity',
                'updated_at',
            ]
        )

    sale.subtotal = subtotal
    sale.grand_total = grand_total
    sale.stock_applied = True

    sale.save(
        update_fields=[
            'subtotal',
            'grand_total',
            'stock_applied',
            'updated_at',
        ]
    )

    return sale