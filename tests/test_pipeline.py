import tempfile
import unittest
from pathlib import Path

from app.config import AppConfig
from app.pipeline import CoursePipeline
from app.providers import SimpleProvider


class FakeTranscriber:
    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir

    def transcribe(self, audio_path: Path) -> str:
        return "intro\nconcept\nexample"

    def write_transcript(self, audio_path: Path, transcript: str) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        path = self.output_dir / f"{audio_path.stem}.txt"
        path.write_text(transcript, encoding="utf-8")
        return path


class CoursePipelineTest(unittest.TestCase):
    def test_processes_local_audio_with_injected_transcriber(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            audio_path = tmp_path / "lesson.mp3"
            audio_path.write_bytes(b"fake audio")
            config = AppConfig(
                downloads_dir=tmp_path / "downloads",
                transcripts_dir=tmp_path / "transcripts",
                summaries_dir=tmp_path / "summaries",
                output_dir=tmp_path / "output",
            )
            pipeline = CoursePipeline(provider=SimpleProvider(), config=config)
            pipeline.transcriber = FakeTranscriber(config.transcripts_dir)

            artifacts = pipeline.process(str(audio_path))

            self.assertEqual(artifacts.audio_path, audio_path)
            self.assertEqual(
                artifacts.transcript_path.read_text(encoding="utf-8"),
                "intro\nconcept\nexample",
            )
            self.assertEqual(artifacts.summary_path, tmp_path / "output" / "lesson-study-notes.md")
            self.assertTrue(artifacts.summary_path.read_text(encoding="utf-8").startswith("# Summary"))


if __name__ == "__main__":
    unittest.main()
