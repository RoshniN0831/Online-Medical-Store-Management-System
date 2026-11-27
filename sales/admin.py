from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    list_display = (
        'invoice_number',
        'customer',
        'sale_date',
        'subtotal',
        'discount',
        'tax',
        'grand_total',
        'payment_method',
        'status',
    )

    list_filter = (
        'payment_method',
        'status',
        'sale_date',
    )

    search_fields = (
        'invoice_number',
        'customer__name',
        'customer__phone',
    )

    ordering = ('-sale_date', '-id')

    inlines = [SaleItemInline]

    list_per_page = 20


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):

    list_display = (
        'sale',
        'medicine',
        'quantity',
        'unit_price',
        'total_price',
    )

    search_fields = (
        'sale__invoice_number',
        'medicine__name',
    )