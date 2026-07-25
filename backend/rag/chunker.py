from __future__ import annotations
import re

"""
Chunking utilities for the MailIQ Retrieval-Augmented Generation (RAG) pipeline.

This module is responsible for splitting long email bodies into smaller,
semantically meaningful chunks before they are embedded and indexed into
the vector database.

Public API:
    chunk_email(body: str) -> list[str]

Internal helpers:
    _normalize_text()
    _split_into_paragraphs()
    _estimate_tokens()
    _split_into_sentences()
    _chunk_large_paragraph()
"""

MAX_CHUNK_TOKENS = 300
OVERLAP_TOKENS = 50


def chunk_email(body: str) -> list[str]:
    normalized = _normalize_text(body)
    paragraphs = _split_into_paragraphs(normalized)

    chunks = []

    for paragraph in paragraphs:
        if _estimate_tokens(paragraph) <= MAX_CHUNK_TOKENS:
            chunks.append(paragraph)
        else:
            chunks.extend(_chunk_large_paragraph(paragraph))

    return chunks


def _normalize_text(text: str) -> str:
    # Normalize Windows/Mac line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove trailing whitespace from each line
    lines = [line.rstrip() for line in text.split("\n")]
    text = "\n".join(lines)

    # Collapse multiple spaces (but preserve newlines)
    text = re.sub(r"[ ]{2,}", " ", text)

    # Collapse 3+ blank lines into a single blank line
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
    


def _split_into_paragraphs(text: str) -> list[str]:
    """
    Split normalized text into paragraphs.

    Empty paragraphs are discarded.
    """
    paragraphs = [paragraph.strip() for paragraph in text.split("\n\n")]
    return [paragraph for paragraph in paragraphs if paragraph]


def _estimate_tokens(text: str) -> int:
    return len(text.split())


def _split_into_sentences(text: str) -> list[str]:
    if not text.strip():
        return []

    sentences = re.split(r"(?<=[.!?])\s+", text)

    return [sentence.strip() for sentence in sentences if sentence.strip()]


def _chunk_large_paragraph(paragraph: str) -> list[str]:
    """
    Split an oversized paragraph into smaller chunks using
    sentence-aware chunking with token overlap.
    """

    sentences = _split_into_sentences(paragraph)

    if not sentences:
        return []

    chunks = []

    current_sentences = []
    current_tokens = 0

    for sentence in sentences:

        sentence_tokens = _estimate_tokens(sentence)

        # Sentence itself exceeds chunk size
        if sentence_tokens >= MAX_CHUNK_TOKENS:

            if current_sentences:
                chunks.append(" ".join(current_sentences))
                current_sentences = []
                current_tokens = 0

            words = sentence.split()

            start = 0

            while start < len(words):

                end = start + MAX_CHUNK_TOKENS

                chunk_words = words[start:end]

                chunks.append(" ".join(chunk_words))

                start += MAX_CHUNK_TOKENS - OVERLAP_TOKENS

            continue

        if current_tokens + sentence_tokens <= MAX_CHUNK_TOKENS:

            current_sentences.append(sentence)
            current_tokens += sentence_tokens

        else:

            chunks.append(" ".join(current_sentences))

            overlap = []
            overlap_tokens = 0

            for prev in reversed(current_sentences):

                prev_tokens = _estimate_tokens(prev)

                if overlap_tokens + prev_tokens > OVERLAP_TOKENS:
                    break

                overlap.insert(0, prev)
                overlap_tokens += prev_tokens

            current_sentences = overlap + [sentence]

            current_tokens = overlap_tokens + sentence_tokens

    if current_sentences:
        chunks.append(" ".join(current_sentences))

    return chunks