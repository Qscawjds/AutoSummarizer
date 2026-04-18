"""Main extractive summarization pipeline."""

from math import ceil

from preprocessing import preprocess_text
from redundancy import remove_redundant_sentences
from sentence_splitter import split_sentences
from tfidf_scoring import compute_tfidf_scores


def summarize(text, ratio=0.35):
    """Generate an extractive summary from Thai text."""
    sentences = split_sentences(text)
    if not sentences:
        return ""

    if len(sentences) == 1:
        return sentences[0]

    processed_sentences = preprocess_text(sentences)
    scores = compute_tfidf_scores(processed_sentences)

    target_count = max(1, ceil(len(sentences) * ratio))
    ranked_indices = sorted(
        range(len(sentences)),
        key=lambda index: scores[index],
        reverse=True,
    )

    chosen_sentences = []
    chosen_indices = []

    for index in ranked_indices:
        candidate_sentence = sentences[index]
        candidate_selection = chosen_sentences + [candidate_sentence]
        filtered_selection = remove_redundant_sentences(candidate_selection)

        # Keep the candidate only when it adds new information.
        if len(filtered_selection) > len(chosen_sentences):
            chosen_sentences.append(candidate_sentence)
            chosen_indices.append(index)

        if len(chosen_sentences) >= target_count:
            break

    if not chosen_sentences:
        chosen_sentences.append(sentences[ranked_indices[0]])
        chosen_indices.append(ranked_indices[0])

    # Preserve original reading order for the final summary.
    ordered_summary = [
        sentence for _, sentence in sorted(zip(chosen_indices, chosen_sentences))
    ]
    return " ".join(ordered_summary)
