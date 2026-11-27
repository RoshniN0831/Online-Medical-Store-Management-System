from django.contrib import admin
from .models import Purchase, PurchaseItem


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = (
        'invoice_number',
        'supplier',
        'purchase_date',
        'total_amount',
        'status',
    )

    list_filter = (
        'status',
        'purchase_date',
    )

    search_fields = (
        'invoice_number',
        'supplier__company_name',
    )

    ordering = ('-purchase_date', '-id')

    inlines = [PurchaseItemInline]

    list_per_page = 20


@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = (
        'purchase',
        'medicine',
        'quantity',
        'unit_price',
        'total_price',
    )

    search_fields = (
        'purchase__invoice_number',
        'medicine__name',
    )