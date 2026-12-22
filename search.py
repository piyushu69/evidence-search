"""Extractive search over an invented handbook."""

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = {
    "travel": "Submit travel receipts within 14 days of returning.",
    "access": "Temporary access badges expire after 24 hours.",
    "library": "Library loans renew automatically after two weeks.",
    "rooms": "Meeting rooms allow bookings up to 30 days ahead.",
    "backup": "Database backups run nightly at midnight.",
    "hardware": "Return borrowed laptops to the equipment desk.",
    "food": "Lunch vouchers are valid on weekdays.",
    "parking": "Visitor parking requires a permit from reception.",
}


class Search:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.index = self.vectorizer.fit_transform(DOCS.values())

    def query(self, text, threshold=0.25):
        scores = cosine_similarity(self.vectorizer.transform([text]), self.index)[0]
        i = int(scores.argmax())
        return (list(DOCS)[i] if scores[i] >= threshold else None, float(scores[i]))


def baseline(text):
    tokens = set(re.findall(r"\w+", text.lower()))
    scores = {
        key: len(tokens.intersection(re.findall(r"\w+", doc.lower())))
        for key, doc in DOCS.items()
    }
    return max(scores, key=scores.get) if max(scores.values()) else None


if __name__ == "__main__":
    import sys

    key, score = Search().query(
        " ".join(sys.argv[1:]) or "When do temporary badges expire?"
    )
    print(
        f"[{key}] {DOCS[key]} (similarity {score:.3f})"
        if key
        else "No supporting passage."
    )
