from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [

    path(
        '',
        TemplateView.as_view(template_name='home.html'),
        name='home'
    ),

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        'accounts/',
        include('accounts.urls')
    ),

    path(
        'internships/',
        include('internships.urls')
    ),

    path(
        'applications/',
        include('applications.urls')
    ),

    path(
        'feedback/',
        include('feedback.urls')
    ),
]