import re

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

UNIT = re.compile(r"^unit\s*[-:]?\s*(\d+)\s*[:.\-]?\s*(.*)", re.IGNORECASE)
BULLET = "•●▪■-*"


def read_syllabus(text):
    """Turn 'Unit 1: Title' headings and the lines below them into a topic table."""
    rows, unit = [], None
    for line in text.splitlines():
        line = line.strip()
        heading = UNIT.match(line)
        if heading:
            unit, title = int(heading.group(1)), heading.group(2)
        elif unit and line:
            topic = line.lstrip(BULLET + " ")
            if topic:
                rows.append({"unit": unit, "title": title, "topic": topic})
    return pd.DataFrame(rows, columns=["unit", "title", "topic"])


def match_topics(questions, topics, threshold=0.1):
    """Give each question the syllabus topic that shares the most words with it."""
    texts = (topics["title"] + " " + topics["topic"]).tolist()
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectorizer.fit(texts + questions)
    scores = cosine_similarity(vectorizer.transform(questions), vectorizer.transform(texts))
    rows = []
    for question, row in zip(questions, scores):
        best = row.argmax()
        found = row[best] >= threshold
        rows.append({
            "question": question,
            "unit": int(topics["unit"].iloc[best]) if found else None,
            "topic": topics["topic"].iloc[best] if found else "No clear match",
            "score": round(float(row[best]), 2),
        })
    return pd.DataFrame(rows)
