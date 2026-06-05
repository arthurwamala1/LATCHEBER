from django.shortcuts import render
from django.shortcuts import redirect

from django.contrib.auth.decorators import login_required

from .forms import FeedbackForm


@login_required
def submit_feedback(request):

    if request.method == 'POST':

        form = FeedbackForm(request.POST)

        if form.is_valid():

            feedback = form.save(commit=False)

            feedback.user = request.user

            feedback.save()

            return redirect('dashboard')

    else:

        form = FeedbackForm()

    return render(
        request,
        'feedback/submit_feedback.html',
        {
            'form': form
        }
    )
