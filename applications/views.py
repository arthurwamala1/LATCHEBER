from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required

from internships.models import Internship

from .models import Application
from .forms import ApplicationForm


@login_required
def apply_for_internship(request, internship_id):

    internship = get_object_or_404(
        Internship,
        id=internship_id
    )

    if request.method == 'POST':

        form = ApplicationForm(request.POST)

        if form.is_valid():

            application = form.save(commit=False)

            application.student = request.user
            application.internship = internship

            application.save()

            return redirect('my_applications')

    else:

        form = ApplicationForm()

    return render(
        request,
        'applications/apply.html',
        {
            'form': form,
            'internship': internship
        }
    )


@login_required
def my_applications(request):

    applications = Application.objects.filter(
        student=request.user
    ).order_by('-applied_at')

    return render(
        request,
        'applications/my_applications.html',
        {
            'applications': applications
        }
    )
@login_required
def applicants(request, internship_id):

    internship = Internship.objects.get(
        id=internship_id
    )

    applications = Application.objects.filter(
        internship=internship
    )

    return render(
        request,
        'applications/applicants.html',
        {
            'applications': applications
        }
    )
@login_required
def approve_application(request, application_id):

    application = Application.objects.get(
        id=application_id
    )

    application.status = 'Approved'

    application.save()

    return redirect('my_applications')

@login_required
def reject_application(request, application_id):

    application = Application.objects.get(
        id=application_id
    )

    application.status = 'Rejected'

    application.save()

    return redirect('my_applications')