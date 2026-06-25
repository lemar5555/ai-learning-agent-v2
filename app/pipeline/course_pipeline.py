"""Course processing pipeline."""

from __future__ import annotations

from pathlib import Path

from app.config import AppConfig
from app.models import CourseArtifacts
from app.providers.base import BaseProvider
from app.skills import DownloaderSkill, SummarizerSkill, TranscriberSkill
from app.storage import ObsidianWriter


class CoursePipeline:
    """Orchestrate download, transcription, summarization, and storage."""

    def __init__(self, provider: BaseProvider, config: AppConfig | None = None) -> None:
        self.config = config or AppConfig()
        self.provider = provider
        self.downloader = DownloaderSkill(self.config.downloads_dir)
        self.transcriber = TranscriberSkill(
            output_dir=self.config.transcripts_dir,
            model_size=self.config.whisper_model_size,
            device=self.config.whisper_device,
            compute_type=self.config.whisper_compute_type,
        )
        self.summarizer = SummarizerSkill(provider)
        self.obsidian_writer = (
            ObsidianWriter(self.config.obsidian_vault)
            if self.config.obsidian_vault
            else None
        )

    def process(self, source: str) -> CourseArtifacts:
        self.config.ensure_directories()
        audio_path = self._resolve_audio(source)

        transcript = self.transcriber.transcribe(audio_path)
        transcript_path = self.transcriber.write_transcript(audio_path, transcript)

        summary = self.summarizer.summarize(transcript)
        summary_filename = f"{audio_path.stem}-study-notes.md"
        summary_path = self.config.output_dir / summary_filename
        summary_path.write_text(summary, encoding="utf-8")

        obsidian_path = None
        if self.obsidian_writer:
            obsidian_path = self.obsidian_writer.write_course_note(summary_filename, summary)

        return CourseArtifacts(
            audio_path=audio_path,
            transcript_path=transcript_path,
            summary_path=summary_path,
            obsidian_path=obsidian_path,
        )

    def _resolve_audio(self, source: str) -> Path:
        if source.startswith(("http://", "https://")):
            return self.downloader.download_audio(source)

        audio_path = Path(source).expanduser()
        if not audio_path.exists():
            raise FileNotFoundError(f"Audio file '{audio_path}' not found.")
        return audio_path

