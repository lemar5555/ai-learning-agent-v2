"""Ollama provider stub."""

from __future__ import annotations

from .base import BaseProvider


class OllamaProvider(BaseProvider):
    """Placeholder for local model summarization via Ollama."""

    def __init__(self, model: str = "llama3.1") -> None:
        self.model = model

    def summarize(self, transcript: str) -> str:
        raise NotImplementedError(
            "OllamaProvider is a stub. Implement the Ollama HTTP API call before use."
        )

