import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline


def load_data(filepath, has_genre=True):
    rows = []
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(" ::: ")
            if has_genre and len(parts) >= 4:
                rows.append({"id": parts[0].strip(), "title": parts[1].strip(),
                              "genre": parts[2].strip(), "plot": parts[3].strip()})
            elif not has_genre and len(parts) >= 3:
                rows.append({"id": parts[0].strip(), "title": parts[1].strip(),
                              "plot": parts[2].strip()})
    return pd.DataFrame(rows)


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def train_best_model(X_train, y_train, X_test, y_test):
    models = {
        "Naive Bayes": Pipeline([
            ("tfidf", TfidfVectorizer(max_features=50_000, ngram_range=(1, 2),
                                      sublinear_tf=True, stop_words="english")),
            ("clf", MultinomialNB(alpha=0.1)),
        ]),
        "Logistic Regression": Pipeline([
            ("tfidf", TfidfVectorizer(max_features=50_000, ngram_range=(1, 2),
                                      sublinear_tf=True, stop_words="english")),
            ("clf", LogisticRegression(C=5, max_iter=1000, solver="saga", n_jobs=-1)),
        ]),
        "Linear SVM": Pipeline([
            ("tfidf", TfidfVectorizer(max_features=50_000, ngram_range=(1, 2),
                                      sublinear_tf=True, stop_words="english")),
            ("clf", LinearSVC(C=0.5, max_iter=2000)),
        ]),
    }

    best_name, best_model, best_acc = None, None, 0
    for name, pipeline in models.items():
        print(f"  Training {name}...", end=" ", flush=True)
        pipeline.fit(X_train, y_train)
        acc = accuracy_score(y_test, pipeline.predict(X_test))
        print(f"Accuracy: {acc*100:.2f}%")
        if acc > best_acc:
            best_acc, best_name, best_model = acc, name, pipeline

    print(f"\nBest model: {best_name} ({best_acc*100:.2f}%)\n")
    return best_model


def predict_loop(model):
    print("=" * 50)
    print("Movie Genre Predictor")
    print("Type a plot summary and press Enter to predict.")
    print("Type 'quit' to exit.")
    print("=" * 50)

    while True:
        print()
        plot = input("Plot summary: ").strip()
        if plot.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if not plot:
            print("Please enter a plot summary.")
            continue

        genre = model.predict([clean_text(plot)])[0]
        print(f"Predicted genre: {genre.upper()}")


if __name__ == "__main__":
    print("Loading data...")
    train_df    = load_data("train_data.txt",         has_genre=True)
    test_df     = load_data("test_data.txt",          has_genre=False)
    solution_df = load_data("test_data_solution.txt", has_genre=True)
    print(f"Train: {len(train_df):,} rows | Test: {len(test_df):,} rows\n")

    train_df["clean_plot"]    = train_df["plot"].apply(clean_text)
    test_df["clean_plot"]     = test_df["plot"].apply(clean_text)
    solution_df["clean_plot"] = solution_df["plot"].apply(clean_text)

    print("Training models...\n")
    model = train_best_model(
        train_df["clean_plot"], train_df["genre"],
        test_df["clean_plot"],  solution_df["genre"],
    )

    predict_loop(model)
