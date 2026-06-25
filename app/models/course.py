"""Course processing models."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CourseArtifacts:
    """Files produced by one course-processing run."""

    audio_path: Path
    transcript_path: Path
    summary_path: Path
    obsidian_path: Path | None = None

    def as_dict(self) -> dict[str, str]:
        """Return a CLI-friendly mapping of artifact names to paths."""
        values = {
            "audio": str(self.audio_path),
            "transcript": str(self.transcript_path),
            "summary": str(self.summary_path),
        }
        if self.obsidian_path:
            values["obsidian"] = str(self.obsidian_path)
        return values

