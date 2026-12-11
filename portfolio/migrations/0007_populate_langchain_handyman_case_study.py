from django.db import migrations


LANGCHAIN_CONTENT = {
    "summary": (
        "A Python workflow that turns free-text handyman requests into itemized "
        "estimates, calendar-aware appointment options, and draft replies."
    ),
    "business_problem": (
        "A handyman business receives requests in customers' own words. Staff "
        "have to match each request to a service, look up the current price and "
        "fees, and find appointment options that fit the customer's urgency. "
        "Ambiguous requests, bad pricing data, and calendar conflicts need to be "
        "caught before a reply goes out."
    ),
    "key_features": "\n".join([
        "Uses LangChain to map free-text requests to valid service IDs and asks for clarification when the match is uncertain.",
        "Uses LangGraph to route requests through intake, pricing, scheduling, and communication, with early exits for review.",
        "Calculates itemized quotes from Google Sheets and checks Google Calendar for available times within urgency windows.",
        "Previews messages by default. Live delivery uses Gmail and a SQLite record to avoid sending the same request again.",
    ]),
    "contribution": (
        "I built a four-stage LangGraph workflow, connected the Google Sheets, "
        "Calendar, and Gmail integrations, and wrote Python rules for pricing "
        "and scheduling. I added a preview mode and unit tests for fee lookups, "
        "calendar availability, and review cases."
    ),
    "biggest_challenge": (
        "The main design challenge was deciding when the workflow had enough "
        "information to produce a reliable reply. I limited the AI model to "
        "matching the customer's description against the catalog. Python checks "
        "the match, calculates the quote from spreadsheet values, and flags "
        "conflicting preferences or too few available appointments for review."
    ),
    "lessons_learned": (
        "I learned how to use a language model where wording varies and use "
        "explicit rules where results need to be repeatable. Testing pricing "
        "and scheduling with sample data made it possible to check those rules "
        "independently of live API calls or email delivery."
    ),
}


def populate_langchain_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project = project_model.objects.using(schema_editor.connection.alias).filter(
        slug="langchain-agent",
    )
    for field, value in LANGCHAIN_CONTENT.items():
        project.filter(**{field: ""}).update(**{field: value})
    project.filter(tools_used__in=["", "LangChain"]).update(
        tools_used="Python, LangChain, LangGraph, OpenAI, Google Sheets, Google Calendar, Gmail, SQLite",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0006_populate_machine_learning_case_study")]
    operations = [
        migrations.RunPython(populate_langchain_case_study, migrations.RunPython.noop),
    ]
