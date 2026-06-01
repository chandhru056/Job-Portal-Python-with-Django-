from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Job, Resume, Application
from .forms import RegisterForm, ResumeForm


def home(request):
    jobs = Job.objects.all()
    return render(request, 'home.html', {'jobs': jobs})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def job_detail(request, pk):
    job = get_object_or_404(Job, id=pk)
    return render(request, 'job_details.html', {'job': job})


@login_required
def apply_job(request, pk):

    job = get_object_or_404(Job, id=pk)

    if request.method == "POST":

        form = ResumeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()

            Application.objects.create(
                user=request.user,
                job=job,
                resume=resume
            )

            return redirect('home')

    else:
        form = ResumeForm()

    return render(
        request,
        'apply_job.html',
        {'form': form, 'job': job}
    )


@login_required
def my_applications(request):

    applications = Application.objects.filter(
        user=request.user
    )

    return render(
        request,
        'my_application.html',
        {'applications': applications}
    )