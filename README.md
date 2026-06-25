# AI Learning Agent

This repository contains a simple, extensible pipeline for processing
educational videos or audio files into structured study notes. The
pipeline downloads audio (via `yt‑dlp`), transcribes the audio to
text (using [Faster Whisper](https://github.com/openai/whisper) if
available), and then generates a summary with quiz questions and
flashcards via a pluggable provider. The output is saved as
Markdown files and can optionally be copied into an Obsidian vault.

## Directory Layout

```
ai-learning-agent/
├── app/
│   ├── config.py             # Runtime configuration
│   ├── main.py               # CLI entry point
│   ├── models/               # Shared result models
│   ├── pipeline/             # High-level orchestration
│   ├── providers/            # LLM provider abstraction and implementations
│   ├── skills/               # Downloader, transcriber, summarizer skills
│   ├── storage/              # Obsidian and future storage integrations
│   └── utils/
├── data/
│   ├── cache/
│   ├── downloads/
│   ├── output/
│   ├── summaries/
│   └── transcripts/
├── docs/
├── scripts/
│   └── process_course.py     # Compatibility wrapper for app.main
├── tests/
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Quick Start

1. **Install dependencies** (optional):

   - To download videos: install `yt‑dlp` (e.g. `pip install yt-dlp`).
   - To transcribe audio locally: install `faster-whisper` and its
     dependencies (e.g. `pip install faster-whisper`). If these
     packages are not installed, the pipeline will raise an error when
     those steps are invoked.
   - To generate high‑quality summaries, set `OPENAI_API_KEY` in your
     environment and choose the `openai` provider.

2. **Run the pipeline**:

   ```sh
   cd ai-learning-agent
   python -m app.main \
       --input https://www.youtube.com/watch?v=... \
       --provider simple \
       --vault /path/to/ObsidianVault
   ```

   Replace `--provider simple` with `--provider openai` if you have a
   valid OpenAI API key. The script will download the audio, produce
   transcripts and summaries, and copy the study notes into your
   Obsidian vault under a `Courses/` folder.

   To use a local Ollama model:

   ```sh
   ollama pull llama3.1:8b

   python -m app.main \
       --input /path/to/audio.mp3 \
       --provider ollama \
       --model llama3.1:8b
   ```

   If your Ollama server is not running on the default URL, pass:

   ```sh
   --ollama-base-url http://localhost:11434
   ```

   You can also use the compatibility wrapper:

   ```sh
   python scripts/process_course.py --input /path/to/audio.mp3 --provider simple
   ```

## Notes

* If `yt-dlp` or `faster-whisper` are not installed, the download and
  transcription steps will fail. You can bypass the download step by
  providing a path to a local audio file in the `--input` parameter.
* The `SimpleProvider` is a naive fallback that extracts the first few
  lines of the transcript as a summary. It serves as a placeholder
  when no API keys or external models are available.
* This repository is intentionally simple to facilitate extension.
  Additional skills (e.g. question generation, tagging) and providers
  (e.g. local LLMs via Ollama) can be added by following the
  established patterns.

## Development

```sh
python -m unittest discover -s tests
make lint
make format
```

`make lint` and `make format` require the development dependencies from
`pyproject.toml`.
