import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_similar(questions, sources, threshold=0.6):
    """List pairs of questions that share many of the same words."""
    columns = ["score", "question_1", "file_1", "question_2", "file_2"]
    if len(questions) < 2:
        return pd.DataFrame(columns=columns)
    vectors = TfidfVectorizer(stop_words="english").fit_transform(questions)
    scores = cosine_similarity(vectors)
    pairs = [
        (round(float(scores[i, j]), 2), questions[i], sources[i], questions[j], sources[j])
        for i in range(len(questions))
        for j in range(i + 1, len(questions))
        if scores[i, j] >= threshold
    ]
    return pd.DataFrame(pairs, columns=columns).sort_values("score", ascending=False)
