"""Text preprocessing helpers for Thai extractive summarization."""

import os


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYTHAINLP_DATA_DIR = os.path.join(PROJECT_ROOT, "data", "pythainlp-data")
os.makedirs(PYTHAINLP_DATA_DIR, exist_ok=True)
os.environ["PYTHAINLP_DATA_DIR"] = PYTHAINLP_DATA_DIR

from pythainlp.corpus.common import thai_stopwords
from pythainlp.tokenize import word_tokenize
from pythainlp.util import normalize


STOP_WORDS = set(thai_stopwords())


def preprocess_text(sentences):
    """Normalize, tokenize, and remove Thai stopwords from each sentence."""
    processed_sentences = []

    for sentence in sentences:
        # Normalize text to reduce noisy variants before tokenization.
        normalized_sentence = normalize(sentence.strip())
        tokens = word_tokenize(normalized_sentence, keep_whitespace=False)

        # Keep informative tokens and remove empty values and stopwords.
        filtered_tokens = [
            token.strip()
            for token in tokens
            if token.strip() and token.strip() not in STOP_WORDS
        ]

        # Fall back to non-empty tokens when stopword removal clears a sentence.
        if not filtered_tokens:
            filtered_tokens = [token.strip() for token in tokens if token.strip()]

        processed_sentences.append(" ".join(filtered_tokens))

    return processed_sentences
