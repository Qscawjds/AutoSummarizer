"""Redundancy reduction for selected summary sentences."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def remove_redundant_sentences(sentences, threshold=0.8):
    """Remove highly similar sentences using cosine similarity."""
    if not sentences:
        return []

    if len(sentences) == 1:
        return sentences[:]

    vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    tfidf_matrix = vectorizer.fit_transform(sentences)
    similarity_matrix = cosine_similarity(tfidf_matrix)

    selected_indices = []

    for current_index in range(len(sentences)):
        is_redundant = False

        for selected_index in selected_indices:
            # Skip the sentence if it is too similar to an already selected one.
            if similarity_matrix[current_index][selected_index] >= threshold:
                is_redundant = True
                break

        if not is_redundant:
            selected_indices.append(current_index)

    return [sentences[index] for index in selected_indices]
