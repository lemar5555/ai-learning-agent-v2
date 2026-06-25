"""Obsidian note storage."""

from __future__ import annotations

from pathlib import Path


class ObsidianWriter:
    """Write generated course notes into an Obsidian vault."""

    def __init__(self, vault_path: Path, courses_dir: str = "Courses") -> None:
        self.vault_path = vault_path
        self.courses_dir = courses_dir

    def write_course_note(self, filename: str, content: str) -> Path:
        destination_dir = self.vault_path / self.courses_dir
        destination_dir.mkdir(parents=True, exist_ok=True)
        destination = destination_dir / filename
        destination.write_text(content, encoding="utf-8")
        return destination

