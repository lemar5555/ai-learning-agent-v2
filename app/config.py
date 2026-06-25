"""Application configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    """Runtime paths and model settings for the learning pipeline."""

    downloads_dir: Path = Path("data/downloads")
    transcripts_dir: Path = Path("data/transcripts")
    summaries_dir: Path = Path("data/summaries")
    output_dir: Path = Path("data/output")
    cache_dir: Path = Path("data/cache")
    obsidian_vault: Path | None = None
    whisper_model_size: str = "small"
    whisper_device: str = "cpu"
    whisper_compute_type: str = "int8"

    @classmethod
    def from_env(
        cls,
        *,
        downloads_dir: str | None = None,
        transcripts_dir: str | None = None,
        summaries_dir: str | None = None,
        output_dir: str | None = None,
        obsidian_vault: str | None = None,
    ) -> "AppConfig":
        """Build config from explicit values and environment defaults."""
        vault = obsidian_vault or os.getenv("OBSIDIAN_VAULT")
        return cls(
            downloads_dir=Path(downloads_dir or os.getenv("DOWNLOADS_DIR", "data/downloads")),
            transcripts_dir=Path(
                transcripts_dir or os.getenv("TRANSCRIPTS_DIR", "data/transcripts")
            ),
            summaries_dir=Path(summaries_dir or os.getenv("SUMMARIES_DIR", "data/summaries")),
            output_dir=Path(output_dir or os.getenv("OUTPUT_DIR", "data/output")),
            obsidian_vault=Path(vault).expanduser() if vault else None,
            whisper_model_size=os.getenv("WHISPER_MODEL_SIZE", "small"),
            whisper_device=os.getenv("WHISPER_DEVICE", "cpu"),
            whisper_compute_type=os.getenv("WHISPER_COMPUTE_TYPE", "int8"),
        )

    def ensure_directories(self) -> None:
        """Create local data directories used by the pipeline."""
        for directory in (
            self.downloads_dir,
            self.transcripts_dir,
            self.summaries_dir,
            self.output_dir,
            self.cache_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)

