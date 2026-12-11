from django.db import migrations


MEDIA_CONTENT = {
    "summary": (
        "A team-created AI horror trailer for Last Revelation, an original film "
        "concept developed for a simulated $100 million financing pitch."
    ),
    "business_problem": (
        "The team had to convince classmates acting as investors to back an "
        "original movie. The campaign brief called for a short trailer and "
        "three posters that would establish the film's story and visual identity, "
        "while keeping team members recognizable as their characters across "
        "AI-generated scenes."
    ),
    "key_features": "\n".join([
        "A playable horror trailer set around a fictional Baylor smart campus, featuring team members as characters.",
        "Reference-image prompting for a two-shot hallway sequence in which a robot crosses the corridor, then turns toward Seth.",
        "A framing revision used the first wide hallway shot as a reference to regenerate a vertical follow-up shot in widescreen.",
        "Script revisions in InVideo tightened dialogue and explored sound bridges so the audience could follow the story while the imagery kept moving.",
    ]),
    "contribution": (
        "I appeared as the estranged former protégé in the team project. "
        "I contributed to prompt revisions for the hallway sequence featuring my "
        "character and helped refine the trailer script, including the timing of "
        "dialogue over the visuals."
    ),
    "biggest_challenge": (
        "The hardest part was keeping continuity between generated shots while "
        "making the story readable within the trailer's short runtime. One hallway "
        "shot came back in portrait orientation, and early script passes packed too "
        "much dialogue into brief cuts. We used the earlier widescreen frame as a "
        "composition reference and revised the script to let dialogue carry across cuts."
    ),
    "lessons_learned": (
        "I learned to make each prompt revision address a specific problem, such as "
        "matching the framing of the previous shot or giving a line enough time to "
        "sound natural. Comparing each revision with the surrounding shots helped "
        "me evaluate whether it served the story and fit the edit."
    ),
}


def populate_media_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project = project_model.objects.using(schema_editor.connection.alias).filter(
        slug="google-ai-studio-media",
    )
    for field, value in MEDIA_CONTENT.items():
        project.filter(**{field: ""}).update(**{field: value})
    project.filter(tools_used__in=["", "Google AI Studio"]).update(
        tools_used="Google AI Studio, InVideo",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0004_populate_handyman_case_study")]
    operations = [migrations.RunPython(populate_media_case_study, migrations.RunPython.noop)]
