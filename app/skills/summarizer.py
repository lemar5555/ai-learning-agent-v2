"""Summary generation skill."""

from __future__ import annotations

from app.providers.base import BaseProvider


class SummarizerSkill:
    """Generate study notes using a provider."""

    def __init__(self, provider: BaseProvider) -> None:
        self.provider = provider

    def summarize(self, transcript: str) -> str:
        return self.provider.summarize(transcript)

