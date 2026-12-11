from django.db import migrations


PICKLEBALL_CONTENT = {
    "summary": (
        "A mobile-friendly Django app for Waco Regional that manages pickleball "
        "divisions, court schedules, scoring, and playoffs in one league."
    ),
    "business_problem": (
        "Waco Regional needed to run several pickleball divisions across up to "
        "eight shared courts. The existing tools limited leagues to 12 games, "
        "which could force organizers to create a second league just to advance "
        "qualifiers. Organizers needed control over roster size, game count, "
        "court count, and round timing. Players needed a quick way to find their "
        "court and record scores from a phone, including on nights with spotty Wi-Fi."
    ),
    "key_features": "\n".join([
        "Keeps Beginner, Intermediate, and Advanced divisions under one league. Supports women’s, men’s, and mixed play, plus Scramble with rotating doubles partners.",
        "Schedules round-robin play on one day or over four weekly sessions. Organizers choose the roster, game counts, round duration, and up to eight courts. Divisions at the same venue cannot reserve the same court for overlapping sessions.",
        "Uses separate player and read-only spectator codes per division. Administrators can delegate league management to co-administrators.",
        "Shows rounds and court assignments on mobile. Both sides can confirm a submitted score, and player edits close at the nightly lock.",
        "Rankings track wins and losses. Regular-season playoff seeding uses wins, total points, then point differential. An optional single-elimination bracket stays in the same league.",
        "Supports first-to-11 regular-season scoring and win-by-two playoffs. Players can download the schedule as a PDF and retry a locally saved score draft before the lock if their connection drops.",
    ]),
    "contribution": (
        "I built the Django league manager around Waco Regional’s scheduling and "
        "scoring needs. I modeled leagues, divisions, rosters, and matches, then "
        "connected schedule generation, division access, score confirmation, and "
        "playoff seeding in a mobile-friendly interface."
    ),
    "biggest_challenge": (
        "The hardest part was fitting fair schedules onto shared courts. A "
        "fixed-team division needs balanced matchups, while an odd-sized Scramble "
        "also needs partner rotation and byes. The scheduler has to spread play "
        "across the chosen dates, avoid overlapping court reservations, and keep "
        "results in the same division for standings and playoff seeding."
    ),
    "lessons_learned": (
        "I learned to treat league rules as constraints the app can validate "
        "before publishing a schedule. I also learned to account for what happens "
        "after a match: both sides need to agree on a score, late edits must be "
        "controlled, and standings have to explain how teams earned their seeds."
    ),
}


def populate_pickleball_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project = project_model.objects.using(schema_editor.connection.alias).filter(
        slug="pickleball-site",
    )
    for field, value in PICKLEBALL_CONTENT.items():
        if field != "summary":
            project.filter(**{field: ""}).update(**{field: value})
    project.filter(summary__in=["", "A pickleball website built with Django."]).update(
        summary=PICKLEBALL_CONTENT["summary"],
    )
    project.filter(tools_used__in=["", "Django"]).update(
        tools_used="Python, Django, SQLite, HTML and CSS",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0007_populate_langchain_handyman_case_study")]
    operations = [
        migrations.RunPython(populate_pickleball_case_study, migrations.RunPython.noop),
    ]
