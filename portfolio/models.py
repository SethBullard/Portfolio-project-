from django.db import models
from django.urls import reverse


class Project(models.Model):
    class Category(models.TextChoices):
        AI = "ai", "Applied AI"
        AUTOMATION = "automation", "Workflow Automation"
        MEDIA = "media", "Generative Media"
        ML = "ml", "Machine Learning"
        WEB = "web", "Web Development"

    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=240, blank=True)
    category = models.CharField(max_length=20, choices=Category.choices)
    tools_used = models.CharField(max_length=240, blank=True, help_text="Separate tools with commas.")
    business_problem = models.TextField(blank=True)
    key_features = models.TextField(blank=True, help_text="Enter one feature per line.")
    contribution = models.TextField(blank=True)
    biggest_challenge = models.TextField(blank=True)
    lessons_learned = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True)
    image_alt = models.CharField(max_length=240, blank=True)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title", "pk"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project_detail", kwargs={"slug": self.slug})

    @property
    def tools(self):
        return [tool.strip() for tool in self.tools_used.split(",") if tool.strip()]

    @property
    def features(self):
        return [line.strip() for line in self.key_features.splitlines() if line.strip()]


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField(max_length=4000)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "contact message"

    def __str__(self):
        return f"Message from {self.name}"
