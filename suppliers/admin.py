
from django.contrib import admin
from .models import Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = (
        'company_name',
        'name',
        'phone',
        'email',
        'city',
        'is_active',
    )

    list_filter = (
        'is_active',
        'state',
        'city',
    )

    search_fields = (
        'company_name',
        'name',
        'phone',
        'email',
        'gst_number',
    )

    ordering = ('company_name',)

    list_per_page = 20