"""Train a game-rating classifier and export predictions and evaluation to Excel.

Run: .venv/bin/python python.py
Optional: --data-dir /path/to/csv/files --output /path/to/results.xlsx
"""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path.home() / "Downloads")
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "game_rating_predictions.xlsx")
    args = parser.parse_args()

    # 1. Load each CSV as a pandas DataFrame.
    train = pd.read_csv(args.data_dir / "game_ratings_train.csv")
    test = pd.read_csv(args.data_dir / "game_ratings_test.csv")
    target_names = pd.read_csv(args.data_dir / "game_ratings_target_names.csv")
    if target_names["target_class"].duplicated().any():
        raise ValueError("Each rating code must have exactly one lookup entry.")
    rating_lookup = target_names.set_index("target_class")["target_name"]

    # 2. Separate predictors (X) from the answer (y). Never use Target as a predictor.
    X_train = train.drop(columns=["title", "Target"])
    y_train = train[["Target"]]  # Double brackets preserve a separate DataFrame.
    X_test = test.drop(columns=["title", "Target"], errors="ignore")
    if set(X_test.columns) != set(X_train.columns):
        raise ValueError("Training and test predictor columns must match.")
    X_test = X_test.loc[:, X_train.columns]  # Match training column order.
    for name, frame in [("X_train", X_train), ("X_test", X_test)]:
        if frame.isna().any().any() or not frame.isin([0, 1]).all().all():
            raise ValueError(f"{name} must contain only nonmissing binary attributes.")
    if not y_train["Target"].isin(rating_lookup.index).all():
        raise ValueError("Training ratings include missing or unknown codes.")

    # 3. Fit a reproducible classification model using only the training data.
    # Codes represent categories, so this is classification rather than regression.
    model = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train["Target"])  # sklearn expects a one-dimensional target.

    # 4. Predict unseen test rows and translate numeric codes into rating names.
    predicted_codes = model.predict(X_test)
    predictions = pd.DataFrame({
        "Game Title": test["title"],
        "Predicted Rating Code": predicted_codes,
        "Predicted Rating": pd.Series(predicted_codes).map(rating_lookup),
    })
    sheets = {"Predictions": predictions, "Rating Lookup": target_names}

    # 5. If test answers are available, evaluate AFTER fitting and predicting.
    if "Target" in test.columns:
        actual = test["Target"]
        if not actual.isin(rating_lookup.index).all():
            raise ValueError("Test ratings include missing or unknown codes.")
        predictions["Actual Rating"] = actual.map(rating_lookup)
        predictions["Correct Prediction"] = actual.eq(predicted_codes)
        accuracy = accuracy_score(actual, predicted_codes)
        baseline_code = y_train["Target"].mode().iloc[0]
        baseline_accuracy = actual.eq(baseline_code).mean()
        labels = target_names["target_class"].tolist()
        names = target_names["target_name"].tolist()
        report = classification_report(
            actual, predicted_codes, labels=labels, target_names=names,
            output_dict=True, zero_division=0,
        )
        sheets["Metrics"] = pd.DataFrame({
            "Metric": ["Test accuracy", "Majority-class baseline accuracy", "Training rows", "Test rows", "Predictor count"],
            "Value": [accuracy, baseline_accuracy, len(train), len(test), X_train.shape[1]],
        })
        # Shared titles can make the overall score optimistic for new games.
        seen_title = test["title"].isin(train["title"])
        predictions["Title Appears in Training"] = seen_title
        extra_metrics = [("Test rows with a training title", int(seen_title.sum()))]
        if (~seen_title).any():
            unseen_accuracy = accuracy_score(actual[~seen_title], predicted_codes[~seen_title])
            extra_metrics.append(("Accuracy on titles absent from training", unseen_accuracy))
            print(f"Accuracy on titles absent from training: {unseen_accuracy:.2%}")
        sheets["Metrics"] = pd.concat([
            sheets["Metrics"], pd.DataFrame(extra_metrics, columns=["Metric", "Value"])
        ], ignore_index=True)
        sheets["Class Report"] = pd.DataFrame(report).T.rename_axis("Rating").reset_index()
        matrix = pd.DataFrame(confusion_matrix(actual, predicted_codes, labels=labels),
                              index=names, columns=[f"Predicted: {n}" for n in names])
        sheets["Confusion Matrix"] = matrix.rename_axis("Actual Rating").reset_index()
        print(f"Test accuracy: {accuracy:.2%} ({int(predictions['Correct Prediction'].sum())}/{len(test)})")
        print(f"Majority-class baseline accuracy: {baseline_accuracy:.2%}")

    # 6. Save an Excel workbook. Input CSV files remain the source data.
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(args.output, engine="openpyxl") as writer:
        for sheet_name, frame in sheets.items():
            frame.to_excel(writer, sheet_name=sheet_name, index=False)
            worksheet = writer.sheets[sheet_name]
            worksheet.freeze_panes = "A2"
            worksheet.auto_filter.ref = worksheet.dimensions
            for cells in worksheet.columns:
                width = max(len(str(cell.value or "")) for cell in cells)
                worksheet.column_dimensions[cells[0].column_letter].width = min(width + 2, 65)
    print(f"X_train: {X_train.shape}; y_train: {y_train.shape}; X_test: {X_test.shape}")
    print(f"Excel output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
