import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def revision_list(questions, marks, threshold=0.6):
    """Merge similar questions, then put repeated and high-mark ones first."""
    scores = cosine_similarity(TfidfVectorizer(stop_words="english").fit_transform(questions))
    used, rows = set(), []
    for i, question in enumerate(questions):
        if i in used:
            continue
        group = [j for j in range(len(questions)) if j not in used and (j == i or scores[i, j] >= threshold)]
        used.update(group)
        group_marks = [marks[j] for j in group if pd.notna(marks[j])]
        rows.append({
            "question": question,
            "times_seen": len(group),
            "max_marks": max(group_marks, default=0),
        })
    table = pd.DataFrame(rows)
    return table.sort_values(["times_seen", "max_marks"], ascending=False, ignore_index=True)
