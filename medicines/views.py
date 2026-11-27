from django.db import models
from django.db.models import Q
from django.shortcuts import render, redirect

from .models import Medicine
from .forms import MedicineForm


def medicine_list(request):

    medicines = Medicine.objects.select_related(
        'category'
    ).all().order_by('name')

    search_query = request.GET.get(
        'search',
        ''
    ).strip()

    category_filter = request.GET.get(
        'category',
        ''
    ).strip()

    stock_filter = request.GET.get(
        'stock',
        ''
    ).strip()


    # -----------------------------
    # SEARCH
    # -----------------------------

    if search_query:

        medicines = medicines.filter(
            Q(name__icontains=search_query)
            | Q(generic_name__icontains=search_query)
            | Q(manufacturer__icontains=search_query)
            | Q(batch_number__icontains=search_query)
        )


    # -----------------------------
    # CATEGORY FILTER
    # -----------------------------

    if category_filter:

        medicines = medicines.filter(
            category_id=category_filter
        )


    # -----------------------------
    # STOCK FILTER
    # -----------------------------

    if stock_filter == 'low':

        medicines = medicines.filter(
            stock_quantity__lte=models.F(
                'minimum_stock'
            )
        )

    elif stock_filter == 'out':

        medicines = medicines.filter(
            stock_quantity=0
        )


    # -----------------------------
    # CATEGORIES
    # -----------------------------

    categories = (
        Medicine
        .category
        .field
        .related_model
        .objects.all()
        .order_by('name')
    )


    context = {
        'medicines': medicines,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
        'stock_filter': stock_filter,
    }


    return render(
        request,
        'medicines/medicine_list.html',
        context
    )


# =================================
# ADD MEDICINE
# =================================

def add_medicine(request):

    if request.method == 'POST':

        form = MedicineForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect(
                'medicine_list'
            )

    else:

        form = MedicineForm()


    context = {
        'form': form,
    }


    return render(
        request,
        'medicines/add_medicine.html',
        context
    )

# =================================
# MEDICINE DETAIL
# =================================

def medicine_detail(request, pk):

    medicine = Medicine.objects.select_related(
        'category'
    ).get(pk=pk)

    return render(
        request,
        'medicines/medicine_detail.html',
        {
            'medicine': medicine,
        }
    )

# =================================
# EDIT MEDICINE
# =================================

def edit_medicine(request, pk):

    medicine = Medicine.objects.get(pk=pk)

    if request.method == 'POST':

        form = MedicineForm(
            request.POST,
            request.FILES,
            instance=medicine
        )

        if form.is_valid():

            form.save()

            return redirect(
                'medicine_detail',
                pk=medicine.pk
            )

    else:

        form = MedicineForm(
            instance=medicine
        )

    return render(
        request,
        'medicines/edit_medicine.html',
        {
            'form': form,
            'medicine': medicine,
        }
    )