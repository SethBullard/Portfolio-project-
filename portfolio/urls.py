from django.urls import path
from django.views.generic import TemplateView

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", TemplateView.as_view(template_name="portfolio/about.html"), name="about"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("skills/", TemplateView.as_view(template_name="portfolio/skills.html"), name="skills"),
    path("resume/", TemplateView.as_view(template_name="portfolio/resume.html"), name="resume"),
    path("contact/", views.contact, name="contact"),
]
