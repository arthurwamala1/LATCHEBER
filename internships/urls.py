from django.urls import path

from . import views

urlpatterns = [

    path(
        '',
        views.internship_list,
        name='internship_list'
    ),

    path(
        '<int:pk>/',
        views.internship_detail,
        name='internship_detail'
    ),

    path(
        'create/',
        views.create_internship,
        name='create_internship'
    ),

    path(
        'update/<int:pk>/',
        views.update_internship,
        name='update_internship'
    ),

    path(
        'delete/<int:pk>/',
        views.delete_internship,
        name='delete_internship'
    ),
]