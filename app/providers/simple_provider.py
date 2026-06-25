"""Offline summarization provider."""

from __future__ import annotations

from .base import BaseProvider


class SimpleProvider(BaseProvider):
    """Naive provider used for offline runs and tests."""

    def summarize(self, transcript: str) -> str:
        lines = [line.strip() for line in transcript.splitlines() if line.strip()]
        summary = "\n".join(lines[:5]) or "No transcript content was available."
        return f"# Summary\n\n{summary}\n"

