import unittest
from urllib.error import URLError

from app.providers import OllamaProvider, SimpleProvider


class SimpleProviderTest(unittest.TestCase):
    def test_uses_first_five_non_empty_lines(self) -> None:
        transcript = "\n".join(["one", "", "two", "three", "four", "five", "six"])

        summary = SimpleProvider().summarize(transcript)

        self.assertEqual(summary, "# Summary\n\none\ntwo\nthree\nfour\nfive\n")


class FakeResponse:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def read(self) -> bytes:
        return self.body


class OllamaProviderTest(unittest.TestCase):
    def test_sends_generate_request_and_returns_response(self) -> None:
        captured = {}

        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["timeout"] = timeout
            captured["body"] = request.data.decode("utf-8")
            return FakeResponse(b'{"response": "# Notes\\n\\nSummary", "done": true}')

        provider = OllamaProvider(
            model="llama3.1:8b",
            base_url="http://localhost:11434",
            timeout=12,
            urlopen_func=fake_urlopen,
        )

        summary = provider.summarize("AWS Bedrock overview")

        self.assertEqual(summary, "# Notes\n\nSummary")
        self.assertEqual(captured["url"], "http://localhost:11434/api/generate")
        self.assertEqual(captured["timeout"], 12)
        self.assertIn('"model": "llama3.1:8b"', captured["body"])
        self.assertIn('"stream": false', captured["body"])
        self.assertIn("AWS Bedrock overview", captured["body"])

    def test_raises_clear_error_when_ollama_is_unreachable(self) -> None:
        def fake_urlopen(_request, timeout):
            del timeout
            raise URLError("connection refused")

        provider = OllamaProvider(urlopen_func=fake_urlopen)

        with self.assertRaisesRegex(RuntimeError, "Could not connect to Ollama"):
            provider.summarize("transcript")


if __name__ == "__main__":
    unittest.main()
