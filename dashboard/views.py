from django.db.models import F, Sum
from django.utils import timezone
from django.shortcuts import render

from medicines.models import Medicine
from sales.models import Sale
from purchases.models import Purchase


def dashboard(request):

    # -----------------------------
    # MEDICINE STATISTICS
    # -----------------------------

    total_medicines = Medicine.objects.count()

    total_stock = (
        Medicine.objects.aggregate(
            total=Sum('stock_quantity')
        )['total']
        or 0
    )


    # -----------------------------
    # LOW STOCK
    # -----------------------------

    low_stock_medicines = Medicine.objects.filter(
        stock_quantity__lte=F('minimum_stock')
    ).order_by('stock_quantity')

    low_stock_count = low_stock_medicines.count()


    # -----------------------------
    # TODAY'S SALES
    # -----------------------------

    today = timezone.localdate()

    todays_sales = Sale.objects.filter(
        sale_date__date=today,
        status='completed'
    )

    todays_sales_amount = (
        todays_sales.aggregate(
            total=Sum('grand_total')
        )['total']
        or 0
    )

    todays_sales_count = todays_sales.count()


    # -----------------------------
    # RECENT SALES
    # -----------------------------

    recent_sales = Sale.objects.select_related(
        'customer'
    ).filter(
        status='completed'
    ).order_by(
        '-sale_date'
    )[:5]


    # -----------------------------
    # RECENT PURCHASES
    # -----------------------------

    recent_purchases = Purchase.objects.select_related(
        'supplier'
    ).order_by(
        '-purchase_date'
    )[:5]


    # -----------------------------
    # CONTEXT
    # -----------------------------

    context = {

        'total_medicines': total_medicines,

        'total_stock': total_stock,

        'low_stock_count': low_stock_count,

        'low_stock_medicines': low_stock_medicines[:5],

        'todays_sales_amount': todays_sales_amount,

        'todays_sales_count': todays_sales_count,

        'recent_sales': recent_sales,

        'recent_purchases': recent_purchases,

    }


    return render(
        request,
        'dashboard/dashboard.html',
        context
    )