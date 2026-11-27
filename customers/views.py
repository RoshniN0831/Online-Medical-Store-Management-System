from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CustomerForm
from .models import Customer


# =================================
# CUSTOMER LIST
# =================================

def customer_list(request):

    customers = Customer.objects.all().order_by('name')

    search_query = request.GET.get(
        'search',
        ''
    ).strip()

    # -----------------------------
    # SEARCH
    # -----------------------------

    if search_query:

        customers = customers.filter(
            Q(name__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(email__icontains=search_query)
            | Q(city__icontains=search_query)
        )

    context = {
        'customers': customers,
        'search_query': search_query,
    }

    return render(
        request,
        'customers/customer_list.html',
        context
    )


# =================================
# ADD CUSTOMER
# =================================

def add_customer(request):

    if request.method == 'POST':

        form = CustomerForm(request.POST)

        if form.is_valid():

            customer = form.save()

            messages.success(
                request,
                f'{customer.name} was added successfully.'
            )

            return redirect(
                'customer_list'
            )

    else:

        form = CustomerForm()

    return render(
        request,
        'customers/add_customer.html',
        {
            'form': form,
        }
    )


# =================================
# CUSTOMER DETAIL
# =================================

def customer_detail(request, pk):

    customer = get_object_or_404(
        Customer,
        pk=pk
    )

    return render(
        request,
        'customers/customer_detail.html',
        {
            'customer': customer,
        }
    )


# =================================
# EDIT CUSTOMER
# =================================

def edit_customer(request, pk):

    customer = get_object_or_404(
        Customer,
        pk=pk
    )

    if request.method == 'POST':

        form = CustomerForm(
            request.POST,
            instance=customer
        )

        if form.is_valid():

            customer = form.save()

            messages.success(
                request,
                f'{customer.name} was updated successfully.'
            )

            return redirect(
                'customer_detail',
                pk=customer.pk
            )

    else:

        form = CustomerForm(
            instance=customer
        )

    return render(
        request,
        'customers/edit_customer.html',
        {
            'form': form,
            'customer': customer,
        }
    )


# =================================
# DELETE CUSTOMER
# =================================

def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer_name = customer.name

        try:
            customer.delete()

            messages.success(
                request,
                f'{customer_name} was deleted successfully.'
            )

            return redirect('customer_list')

        except ProtectedError:
            messages.error(
                request,
                f'{customer_name} cannot be deleted because this customer '
                f'has existing sales or transaction records.'
            )

            return redirect(
                'customer_detail',
                pk=customer.pk
            )

    return render(
        request,
        'customers/delete_customer.html',
        {'customer': customer}
    )