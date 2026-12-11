from django.db import migrations


MACHINE_LEARNING_CONTENT = {
    "summary": (
        "Python projects that learn from labeled examples to predict video game "
        "ratings, recognize handwritten digits, and classify iris flowers."
    ),
    "business_problem": (
        "Reviewing game content against age-rating categories takes time. This "
        "project asks how well a model can suggest a rating based on known game "
        "attributes, then checks those suggestions against the supplied labels."
    ),
    "key_features": "\n".join([
        "Trains a 300-tree random forest on game-content attributes and compares its predictions with known test ratings.",
        "Exports predicted and actual ratings, baseline accuracy, and a breakdown of errors to Excel.",
        "Uses k-nearest neighbors to compare classification on image pixels and flower measurements.",
    ]),
    "contribution": (
        "I prepared the training and test inputs, separated known answers from "
        "the predictor columns, trained the models, and compared the predictions "
        "with the supplied labels. For the game-rating project, I exported "
        "individual predictions and evaluation results to Excel."
    ),
    "biggest_challenge": (
        "Evaluating the model fairly required keeping test answers out of training "
        "and checking whether the same games appeared in both files. I flagged "
        "shared titles and reported accuracy separately for titles absent from training."
    ),
    "lessons_learned": (
        "I learned to judge a classifier against a simple baseline and inspect "
        "which categories it confuses. A high overall score can hide recurring "
        "errors, such as the model's tendency to label some Mature games as Teen."
    ),
}


def populate_machine_learning_case_study(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project = project_model.objects.using(schema_editor.connection.alias).filter(
        slug="machine-learning",
    )
    for field, value in MACHINE_LEARNING_CONTENT.items():
        project.filter(**{field: ""}).update(**{field: value})
    project.filter(tools_used__in=["", "scikit-learn"]).update(
        tools_used="Python, scikit-learn, pandas, Matplotlib, seaborn, Excel",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0005_populate_media_case_study")]
    operations = [
        migrations.RunPython(populate_machine_learning_case_study, migrations.RunPython.noop),
    ]
