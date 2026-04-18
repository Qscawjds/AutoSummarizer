"""Sentence scoring with TF-IDF."""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


def compute_tfidf_scores(sentences):
    """Compute a TF-IDF importance score for each sentence."""
    if not sentences:
        return []

    valid_sentences = [sentence for sentence in sentences if sentence and sentence.strip()]
    if not valid_sentences:
        return [0.0 for _ in sentences]

    vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    try:
        tfidf_matrix = vectorizer.fit_transform(sentences)
    except ValueError:
        # Return neutral scores when the sentence set cannot form a vocabulary.
        return [0.0 for _ in sentences]

    # Average TF-IDF weights are used as sentence importance scores.
    scores = np.asarray(tfidf_matrix.mean(axis=1)).ravel()
    return scores.tolist()
