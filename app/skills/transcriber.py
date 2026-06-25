"""Audio transcription skill."""

from __future__ import annotations

from pathlib import Path

try:
    from faster_whisper import WhisperModel
except ImportError:  # pragma: no cover - optional dependency
    WhisperModel = None  # type: ignore[assignment]


class TranscriberSkill:
    """Transcribe audio files using Faster Whisper."""

    def __init__(
        self,
        output_dir: Path,
        model_size: str = "small",
        device: str = "cpu",
        compute_type: str = "int8",
    ) -> None:
        self.output_dir = output_dir
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type

    def transcribe(self, audio_path: Path) -> str:
        if WhisperModel is None:
            raise RuntimeError(
                "Faster Whisper is not available. Install faster-whisper or provide "
                "another transcription implementation."
            )

        model = WhisperModel(
            self.model_size,
            device=self.device,
            compute_type=self.compute_type,
        )
        segments, _info = model.transcribe(
            str(audio_path),
            beam_size=5,
            vad_filter=True,
            language="en",
        )
        return "\n".join(segment.text.strip() for segment in segments if segment.text.strip())

    def write_transcript(self, audio_path: Path, transcript: str) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        transcript_path = self.output_dir / f"{audio_path.stem}.txt"
        transcript_path.write_text(transcript, encoding="utf-8")
        return transcript_path

