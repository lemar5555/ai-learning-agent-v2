"""Base provider contract."""

from __future__ import annotations

from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Common interface for all language-model providers."""

    @abstractmethod
    def summarize(self, transcript: str) -> str:
        """Generate structured markdown study notes from a transcript."""

    def quiz(self, transcript: str) -> str:
        """Generate quiz material when the provider supports it."""
        return ""

    def flashcards(self, transcript: str) -> str:
        """Generate flashcards when the provider supports it."""
        return ""

