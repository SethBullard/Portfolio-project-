from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Project


def home(request):
    return render(request, "portfolio/home.html", {"projects": Project.objects.all()})


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": Project.objects.all()})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, "portfolio/project_detail.html", {"project": project})


def contact(request):
    form = ContactForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thanks for reaching out. Your message was received.")
        return redirect("contact")
    return render(request, "portfolio/contact.html", {"form": form})
