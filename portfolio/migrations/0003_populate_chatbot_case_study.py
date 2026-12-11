from django.db import migrations


CHATBOT_CONTENT = {
    "summary": (
        "A Chatbase chatbot that helps job seekers evaluate offers, identify what "
        "they can negotiate, and find data to support their requests."
    ),
    "tools_used": "Chatbase",
    "business_problem": (
        "Job seekers reviewing an offer need to decide whether it meets their "
        "priorities, which terms are worth negotiating, and where to find credible "
        "data to support a counteroffer. It can be hard to know where to start "
        "when the offer leaves important questions unanswered."
    ),
    "key_features": "\n".join([
        "Helps users identify what to consider when weighing a job offer.",
        "Suggests terms that may be negotiable and offers general negotiation strategies.",
        "Points users toward sources for researching compensation and supporting a counteroffer.",
        "Includes conversation starters that help users explore the chatbot.",
    ]),
    "contribution": (
        "I defined the chatbot's audience and scope, built it in Chatbase, and "
        "designed its guidance around three tasks: evaluating an offer, deciding "
        "what to negotiate, and finding evidence to support a request."
    ),
    "biggest_challenge": (
        "The main design challenge was making the advice useful when relevant "
        "compensation data depends on the role, location, and employer. I kept "
        "the negotiation guidance general and directed users to research sources "
        "for details specific to their situation."
    ),
    "lessons_learned": (
        "I learned how to give a chatbot a clear purpose and set boundaries for "
        "the advice it provides. I also learned the importance of telling a chatbot "
        "when to rely on its knowledge sources and how to respond when those "
        "sources don't contain the answer."
    ),
}


def populate_chatbot_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    chatbot = project_model.objects.using(schema_editor.connection.alias).filter(slug="chatbot")
    for field, value in CHATBOT_CONTENT.items():
        chatbot.filter(**{field: ""}).update(**{field: value})


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_seed_projects")]
    operations = [migrations.RunPython(populate_chatbot_case_study, migrations.RunPython.noop)]
