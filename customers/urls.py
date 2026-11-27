from django.urls import path

from .views import (
    customer_list,
    add_customer,
    customer_detail,
    edit_customer,
    delete_customer,
)


urlpatterns = [

    path(
        '',
        customer_list,
        name='customer_list'
    ),

    path(
        'add/',
        add_customer,
        name='add_customer'
    ),

    path(
        '<int:pk>/',
        customer_detail,
        name='customer_detail'
    ),

    path(
        '<int:pk>/edit/',
        edit_customer,
        name='edit_customer'
    ),

    path(
        '<int:pk>/delete/',
        delete_customer,
        name='delete_customer'
    ),

]
