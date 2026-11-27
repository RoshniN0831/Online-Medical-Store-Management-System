from django.urls import path

from .views import (
    medicine_list,
    add_medicine,
    medicine_detail,
    edit_medicine,
)


urlpatterns = [

    path(
        '',
        medicine_list,
        name='medicine_list'
    ),

    path(
        'add/',
        add_medicine,
        name='add_medicine'
    ),

    path(
        '<int:pk>/',
        medicine_detail,
        name='medicine_detail'
    ),

    path(
        '<int:pk>/edit/',
        edit_medicine,
        name='edit_medicine'
    ),

]