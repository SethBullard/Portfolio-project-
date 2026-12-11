from django.db import migrations


HANDYMAN_CONTENT = {
    "summary": (
        "An n8n workflow that turns handyman service requests into itemized quotes, "
        "proposed appointment times, and customer emails."
    ),
    "business_problem": (
        "A handyman business needs to turn free-text service requests into consistent "
        "quotes and timely replies. Staff need to identify the right service, look up "
        "current prices and fees, and suggest times that fit the customer's urgency. "
        "Unclear requests and scheduling conflicts need a path to human review."
    ),
    "key_features": "\n".join([
        "A Google Form captures the customer's issue and appointment preferences. Each new response row in Google Sheets triggers n8n.",
        "The Intake Agent preserves the customer's description and matches it to an active catalog service. Unclear requests go to review.",
        "The Pricing Agent retrieves the base price, ZIP-based travel fee, and urgency surcharge from Google Sheets. A separate code step adds them to produce the quote.",
        "The Scheduling Agent proposes three appointment times based on the requested date, preferred time, and urgency window. Conflicts can be routed for review.",
        "The Communications Agent drafts a customer email with the interpreted request, itemized quote, and proposed times. An email check determines whether Gmail sends it.",
    ]),
    "contribution": (
        "I built an n8n workflow around four agents for intake, pricing, scheduling, "
        "and communication. I connected their structured outputs, set up spreadsheet "
        "lookups and quote calculation, and wired the review branches and customer "
        "message to Gmail."
    ),
    "biggest_challenge": (
        "The main design challenge was turning inconsistent customer descriptions "
        "into a service match that downstream steps could use. I used structured "
        "outputs to pass information between agents and added review branches for "
        "unclear requests and scheduling conflicts."
    ),
    "lessons_learned": (
        "I learned to use AI agents for interpreting requests and drafting messages, "
        "spreadsheet lookups for pricing, and code for arithmetic. Keeping fees in "
        "Google Sheets lets the business update future quotes without editing the "
        "workflow. I also learned how structured outputs make it easier to trace "
        "information between agents."
    ),
}


def populate_handyman_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project = project_model.objects.using(schema_editor.connection.alias).filter(
        slug="n8n-agent-workflow",
    )
    for field, value in HANDYMAN_CONTENT.items():
        project.filter(**{field: ""}).update(**{field: value})
    project.filter(tools_used__in=["", "n8n"]).update(
        tools_used="n8n, Google Forms, Google Sheets, OpenAI, JavaScript, Gmail",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_populate_chatbot_case_study")]
    operations = [migrations.RunPython(populate_handyman_case_study, migrations.RunPython.noop)]
