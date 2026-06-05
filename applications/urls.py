from django.urls import path

from . import views

urlpatterns = [

    path(
        'apply/<int:internship_id>/',
        views.apply_for_internship,
        name='apply_for_internship'
    ),

    path(
        'my-applications/',
        views.my_applications,
        name='my_applications'
    ),
    path(
    'applicants/<int:internship_id>/',
    views.applicants,
    name='applicants'
),

path(
    'approve/<int:application_id>/',
    views.approve_application,
    name='approve_application'
),

path(
    'reject/<int:application_id>/',
    views.reject_application,
    name='reject_application'
),
]