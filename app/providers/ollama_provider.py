"""Ollama provider implementation."""

from __future__ import annotations

import json
import os
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .base import BaseProvider

UrlOpen = Callable[..., Any]


class OllamaProvider(BaseProvider):
    """Provider backed by a local Ollama server."""

    def __init__(
        self,
        model: str | None = None,
        base_url: str | None = None,
        timeout: float | None = None,
        urlopen_func: UrlOpen = urlopen,
    ) -> None:
        self.model = model or os.getenv("OLLAMA_MODEL", "llama3.1:8b")
        self.base_url = (
            base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        ).rstrip(
            "/"
        )
        self.timeout = timeout if timeout is not None else float(os.getenv("OLLAMA_TIMEOUT", "120"))
        self._urlopen = urlopen_func

    def summarize(self, transcript: str) -> str:
        prompt = (
            "You are a technical learning assistant. Create structured markdown study "
            "notes from the transcript below.\n\n"
            "Include:\n"
            "1. Overview\n"
            "2. Detailed summary\n"
            "3. Key concepts\n"
            "4. Practical examples or commands if relevant\n"
            "5. Five quiz questions with answers\n"
            "6. Ten flashcards in Q/A format\n\n"
            f"Transcript:\n{transcript}"
        )
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
            },
        }
        request = Request(
            f"{self.base_url}/api/generate",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with self._urlopen(request, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Ollama request failed with HTTP {exc.code}: {detail}") from exc
        except URLError as exc:
            raise RuntimeError(
                "Could not connect to Ollama. Start it with `ollama serve` and make sure "
                f"{self.base_url} is reachable."
            ) from exc

        try:
            data = json.loads(body)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Ollama returned invalid JSON: {body}") from exc

        if error := data.get("error"):
            raise RuntimeError(f"Ollama error: {error}")

        summary = data.get("response")
        if not isinstance(summary, str) or not summary.strip():
            raise RuntimeError("Ollama returned an empty summary.")

        return summary.strip()
