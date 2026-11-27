from django.contrib import admin
from .models import Category, Medicine


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'generic_name',
        'category',
        'manufacturer',
        'selling_price',
        'stock_quantity',
        'minimum_stock',
        'expiry_date',
    )

    list_filter = (
        'category',
        'manufacturer',
    )

    search_fields = (
        'name',
        'generic_name',
        'batch_number',
        'manufacturer',
    )

    ordering = ('name',)

    list_per_page = 20