"""Video download skill."""

from __future__ import annotations

import subprocess
from pathlib import Path


class DownloaderSkill:
    """Download video audio using yt-dlp."""

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir

    def download_audio(self, url: str) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        output_template = str(self.output_dir / "%(title)s.%(ext)s")
        cmd = [
            "yt-dlp",
            "-x",
            "--audio-format",
            "mp3",
            "-o",
            output_template,
            url,
        ]

        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True)
        except FileNotFoundError as exc:
            raise RuntimeError(
                "yt-dlp is not installed. Install it or provide a local audio file."
            ) from exc
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(
                f"yt-dlp failed with exit code {exc.returncode}: {exc.stderr}"
            ) from exc

        files = list(self.output_dir.glob("*.mp3"))
        if not files:
            raise RuntimeError("No MP3 file was downloaded by yt-dlp.")
        return max(files, key=lambda path: path.stat().st_mtime)

