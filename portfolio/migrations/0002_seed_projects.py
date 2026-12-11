from django.db import migrations


PROJECTS = [
    ("Chatbot Project", "chatbot", "ai", "", "", ""),
    ("n8n Agent Workflow Project", "n8n-agent-workflow", "automation", "n8n", "", ""),
    ("LangChain Agent Project", "langchain-agent", "ai", "LangChain", "", ""),
    ("Google AI Studio Media Project", "google-ai-studio-media", "media", "Google AI Studio", "", ""),
    ("Machine Learning Project (scikit-learn)", "machine-learning", "ml", "scikit-learn", "", ""),
    (
        "Pickleball Site Django Project",
        "pickleball-site",
        "web",
        "Django",
        "A pickleball website built with Django.",
        "https://pickleball-site-9xm0.onrender.com/",
    ),
]


def seed_projects(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    projects = project_model.objects.using(schema_editor.connection.alias)
    for order, (title, slug, category, tools, summary, demo) in enumerate(PROJECTS, start=1):
        projects.get_or_create(
            slug=slug,
            defaults={
                "title": title,
                "category": category,
                "tools_used": tools,
                "summary": summary,
                "demo_url": demo,
                "display_order": order,
            },
        )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(seed_projects, migrations.RunPython.noop)]
