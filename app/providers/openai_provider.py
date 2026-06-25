"""OpenAI provider implementation."""

from __future__ import annotations

import os

from .base import BaseProvider
from .simple_provider import SimpleProvider

try:
    from openai import OpenAI
except Exception:  # pragma: no cover - optional dependency
    OpenAI = None  # type: ignore[assignment]


class OpenAIProvider(BaseProvider):
    """Provider backed by the OpenAI API, with offline fallback."""

    def __init__(self, model: str = "gpt-4o", api_key: str | None = None) -> None:
        self.model = model
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self._fallback = SimpleProvider()
        self.client = OpenAI(api_key=self.api_key) if OpenAI and self.api_key else None

    def summarize(self, transcript: str) -> str:
        if self.client is None:
            return self._fallback.summarize(transcript)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a technical learning assistant. Produce structured "
                            "markdown study notes for educational transcripts."
                        ),
                    },
                    {
                        "role": "user",
                        "content": (
                            "Create notes with an overview, detailed summary, key concepts, "
                            "practical examples, five quiz questions with answers, and ten "
                            f"flashcards.\n\nTranscript:\n{transcript}"
                        ),
                    },
                ],
            )
            content = response.choices[0].message.content
            return content.strip() if content else self._fallback.summarize(transcript)
        except Exception:
            return self._fallback.summarize(transcript)

