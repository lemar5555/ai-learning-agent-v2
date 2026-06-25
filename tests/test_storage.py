import unittest

from app.storage import ObsidianWriter


class ObsidianWriterTest(unittest.TestCase):
    def test_writes_course_note(self) -> None:
        with self.subTest("writes into Courses directory"):
            import tempfile
            from pathlib import Path

            with tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                writer = ObsidianWriter(tmp_path)

                result = writer.write_course_note("lesson.md", "# Lesson\n")

                self.assertEqual(result, tmp_path / "Courses" / "lesson.md")
                self.assertEqual(result.read_text(encoding="utf-8"), "# Lesson\n")


if __name__ == "__main__":
    unittest.main()
