"""Command-line entrypoint."""

from __future__ import annotations

import argparse
import logging
import os

try:
    from loguru import logger
except ImportError:  # pragma: no cover - dependency fallback
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    logger = logging.getLogger("ai-learning-agent")

from app.config import AppConfig
from app.pipeline import CoursePipeline
from app.providers import OllamaProvider, OpenAIProvider, SimpleProvider
from app.providers.base import BaseProvider


def build_provider(
    name: str,
    model: str | None,
    ollama_base_url: str | None = None,
) -> BaseProvider:
    """Create the configured provider."""
    if name == "openai":
        return OpenAIProvider(model=model or "gpt-4o", api_key=os.getenv("OPENAI_API_KEY"))
    if name == "ollama":
        return OllamaProvider(model=model, base_url=ollama_base_url)
    return SimpleProvider()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Process a course video or audio file.")
    parser.add_argument(
        "--input",
        "-i",
        required=True,
        help="Video URL or path to a local audio file.",
    )
    parser.add_argument(
        "--provider",
        "-p",
        choices=["simple", "openai", "ollama"],
        default="simple",
        help="Provider to use for summarization.",
    )
    parser.add_argument(
        "--model",
        default=None,
        help=(
            "Provider model name. Defaults to gpt-4o for OpenAI and "
            "OLLAMA_MODEL or llama3.1:8b for Ollama."
        ),
    )
    parser.add_argument(
        "--ollama-base-url",
        default=None,
        help="Ollama server URL. Defaults to OLLAMA_BASE_URL or http://localhost:11434.",
    )
    parser.add_argument("--downloads-dir", default=None)
    parser.add_argument("--transcripts-dir", default=None)
    parser.add_argument("--summaries-dir", default=None)
    parser.add_argument("--output-dir", default=None)
    parser.add_argument(
        "--vault",
        default=None,
        help="Optional Obsidian vault path. Defaults to OBSIDIAN_VAULT.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    provider = build_provider(args.provider, args.model, args.ollama_base_url)
    config = AppConfig.from_env(
        downloads_dir=args.downloads_dir,
        transcripts_dir=args.transcripts_dir,
        summaries_dir=args.summaries_dir,
        output_dir=args.output_dir,
        obsidian_vault=args.vault,
    )
    pipeline = CoursePipeline(provider=provider, config=config)
    artifacts = pipeline.process(args.input)

    logger.info("Processing complete. Files saved:")
    for key, value in artifacts.as_dict().items():
        logger.info(f"{key}: {value}")


if __name__ == "__main__":
    main()

