from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required

from .models import Internship
from .forms import InternshipForm


def internship_list(request):

    query = request.GET.get('q')

    internships = Internship.objects.all()

    if query:
        internships = internships.filter(
            title__icontains=query
        )

    internships = internships.order_by('-created_at')

    return render(
        request,
        'internships/internship_list.html',
        {
            'internships': internships
        }
    )


def internship_detail(request, pk):

    internship = get_object_or_404(
        Internship,
        pk=pk
    )

    return render(
        request,
        'internships/internship_detail.html',
        {
            'internship': internship
        }
    )


@login_required
def create_internship(request):

    if request.method == 'POST':

        form = InternshipForm(request.POST)

        if form.is_valid():

            internship = form.save(commit=False)

            internship.company = request.user

            internship.save()

            return redirect('internship_list')

    else:

        form = InternshipForm()

    return render(
        request,
        'internships/create_internship.html',
        {
            'form': form
        }
    )


@login_required
def update_internship(request, pk):

    internship = get_object_or_404(
        Internship,
        pk=pk
    )

    form = InternshipForm(
        request.POST or None,
        instance=internship
    )

    if form.is_valid():

        form.save()

        return redirect('internship_list')

    return render(
        request,
        'internships/update_internship.html',
        {
            'form': form
        }
    )


@login_required
def delete_internship(request, pk):

    internship = get_object_or_404(
        Internship,
        pk=pk
    )

    if request.method == 'POST':

        internship.delete()

        return redirect('internship_list')

    return render(
        request,
        'internships/delete_internship.html',
        {
            'internship': internship
        }
    )