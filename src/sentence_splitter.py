"""Utilities for splitting Thai text into sentences."""

import os
import re


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYTHAINLP_DATA_DIR = os.path.join(PROJECT_ROOT, "data", "pythainlp-data")
os.makedirs(PYTHAINLP_DATA_DIR, exist_ok=True)
os.environ["PYTHAINLP_DATA_DIR"] = PYTHAINLP_DATA_DIR

from pythainlp.tokenize import sent_tokenize


CONNECTOR_PREFIXES = (
    "และ",
    "โดย",
    "ซึ่ง",
    "จึง",
    "แต่",
    "หรือ",
    "พร้อม",
    "รวมถึง",
    "ขณะที่",
    "หาก",
    "เมื่อ",
    "จะ",
)


def _split_paragraphs(text):
    """Split multi-paragraph text into non-empty paragraph blocks."""
    return [
        paragraph.strip()
        for paragraph in re.split(r"\n\s*\n+", text)
        if paragraph.strip()
    ]


def _merge_short_connector_sentences(sentences):
    """Merge sentence fragments that start with Thai connector words."""
    merged_sentences = []

    for sentence in sentences:
        cleaned_sentence = " ".join(sentence.split())
        if not cleaned_sentence:
            continue

        if merged_sentences and cleaned_sentence.startswith(CONNECTOR_PREFIXES):
            merged_sentences[-1] = f"{merged_sentences[-1]} {cleaned_sentence}"
            continue

        merged_sentences.append(cleaned_sentence)

    return merged_sentences


def _rule_based_sentence_split(paragraph):
    """Split Thai text with lightweight punctuation rules as a safe fallback."""
    normalized_paragraph = " ".join(paragraph.split())
    candidate_sentences = re.split(r"(?<=[.!?])\s+|(?<=\.)\s+|\n+", normalized_paragraph)
    cleaned_sentences = [
        sentence.strip() for sentence in candidate_sentences if sentence.strip()
    ]
    return _merge_short_connector_sentences(cleaned_sentences)


def split_sentences(text):
    """Split Thai text into readable sentence units using PyThaiNLP."""
    if not text or not text.strip():
        return []

    all_sentences = []

    for paragraph in _split_paragraphs(text):
        try:
            # Use PyThaiNLP on each paragraph to preserve natural Thai sentence boundaries.
            paragraph_sentences = sent_tokenize(paragraph)
            cleaned_sentences = [
                sentence.strip() for sentence in paragraph_sentences if sentence.strip()
            ]
            all_sentences.extend(_merge_short_connector_sentences(cleaned_sentences))
        except ModuleNotFoundError:
            # Fall back when optional PyThaiNLP sentence models are not installed.
            all_sentences.extend(_rule_based_sentence_split(paragraph))

    return all_sentences
