import unittest

from app.providers import SimpleProvider


class SimpleProviderTest(unittest.TestCase):
    def test_uses_first_five_non_empty_lines(self) -> None:
        transcript = "\n".join(["one", "", "two", "three", "four", "five", "six"])

        summary = SimpleProvider().summarize(transcript)

        self.assertEqual(summary, "# Summary\n\none\ntwo\nthree\nfour\nfive\n")


if __name__ == "__main__":
    unittest.main()
