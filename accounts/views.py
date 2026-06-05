from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import StudentRegistrationForm
from .forms import CompanyRegistrationForm

from .models import Profile
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.auth.models import User
from internships.models import Internship
from applications.models import Application

def register_student(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            Profile.objects.create(
                user=user,
                role='student',
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address']
            )

            login(request, user)

            return redirect('dashboard')

    else:

        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register_student.html',
        {'form': form}
    )


def register_company(request):

    if request.method == 'POST':

        form = CompanyRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            Profile.objects.create(
                user=user,
                role='company',
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address']
            )

            login(request, user)

            return redirect('dashboard')

    else:

        form = CompanyRegistrationForm()

    return render(
        request,
        'accounts/register_company.html',
        {'form': form}
    )


@login_required
def dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'student'}
    )

    internships_count = Internship.objects.count()

    applications_count = Application.objects.filter(
        student=request.user
    ).count()

    return render(
        request,
        'accounts/dashboard.html',
        {
            'profile': profile,
            'internships_count': internships_count,
            'applications_count': applications_count,
        }
    )
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password'
            )

    return render(
        request,
        'accounts/login.html'
    )


def user_logout(request):

    logout(request)

    return redirect('login')    