from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'phone',
        'email',
        'city',
        'state',
        'created_at',
    )

    search_fields = (
        'name',
        'phone',
        'email',
    )

    list_filter = (
        'city',
        'state',
    )

    ordering = ('name',)

    list_per_page = 20