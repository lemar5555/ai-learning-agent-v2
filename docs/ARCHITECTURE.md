# AI Learning Agent

Version: 0.1

Author: James Brown + ChatGPT

Status: Active Development

---

# Vision

This project is **not** intended to be a simple YouTube summarizer.

The goal is to build a production-quality AI Learning Agent capable of processing educational content into a structured knowledge base.

The agent should become an extensible platform that can:

- download educational videos
- extract captions or audio
- transcribe using Whisper
- summarize using different LLM providers
- generate quizzes
- generate flashcards
- create interview questions
- organize notes in Obsidian
- export to NotebookLM
- integrate with Anki
- eventually support RAG and conversational search

The architecture must remain provider-agnostic and modular.

---

# Long-term Roadmap

Phase 1
✅ Download videos
✅ Whisper transcription
✅ LLM summarization abstraction
✅ Obsidian integration

Phase 2

⬜ Local models (Ollama full implementation)

✅ OpenAI provider

⬜ Claude provider

⬜ Gemini provider

Phase 3

⬜ Obsidian note management

⬜ Tags

⬜ Links

⬜ Templates

⬜ Metadata

Phase 4

⬜ NotebookLM export

⬜ PDF export

⬜ Markdown export

Phase 5

⬜ Flashcards

⬜ Anki integration

⬜ Spaced repetition

Phase 6

⬜ RAG

⬜ Vector database

⬜ Semantic search

Phase 7

⬜ Multi-agent workflow

⬜ Planner Agent

⬜ Research Agent

⬜ Note Generator

⬜ Flashcard Generator

Phase 8

⬜ Web UI

⬜ REST API

⬜ Docker

⬜ Kubernetes deployment

---

# Design Principles

The project must follow:

- SOLID
- Clean Architecture
- Dependency Injection where appropriate
- Single Responsibility Principle
- Strong typing
- Modular design
- Easy testing
- Provider abstraction

Business logic must never depend on a specific AI provider.

---

# Folder Structure

Recommended structure:

```
ai-learning-agent/

README.md

requirements.txt

pyproject.toml

.env.example

.gitignore

Makefile

docs/

app/

tests/

data/
```

Application:

```
app/

config.py

main.py

providers/

skills/

pipeline/

models/

prompts/

storage/

utils/
```

Data:

```
data/

downloads/

transcripts/

summaries/

output/

cache/
```

---

# Current State

Implemented:

Application package layout

Uses:

app/

Responsibilities:

- configuration
- providers
- skills
- pipeline orchestration
- storage integrations
- shared models

Status:

Working

---

Video Downloader

Uses:

yt-dlp

Responsibilities:

- download audio
- return audio path

Status:

Working

---

Transcriber

Uses:

Faster Whisper

Responsibilities:

- transcribe audio
- save transcript

Status:

Working

---

Provider abstraction

Uses:

BaseProvider

Responsibilities:

- isolate provider-specific summarization logic
- support SimpleProvider and OpenAIProvider
- reserve OllamaProvider extension point

Status:

Working, with Ollama stub only

---

Obsidian Writer

Uses:

Markdown files

Responsibilities:

- write course notes into a Courses/ directory in an Obsidian vault

Status:

Working

---

Current Pipeline

```
Video

↓

yt-dlp

↓

Audio

↓

Whisper

↓

Transcript

↓

Provider

↓

Markdown study notes

↓

Optional Obsidian vault
```

---

# Implemented Folder Structure

```
app/
  config.py
  main.py
  providers/
  skills/
  pipeline/
  models/
  prompts/
  storage/
  utils/

tests/

data/
  downloads/
  transcripts/
  summaries/
  output/
  cache/
```

# Next Milestone

Add LLM Provider abstraction.

Create:

```
providers/

base.py

openai.py

ollama.py

claude.py

gemini.py
```

Only OpenAI needs to be implemented first.

Others should contain placeholder implementations.

Every provider must implement:

```
class BaseProvider:

summarize()

generate_quiz()

generate_flashcards()

generate_interview_questions()
```

Pipeline should never know which provider is used.

---

# Skills

Every capability should become an independent skill.

Examples:

DownloaderSkill

TranscriberSkill

SummarizerSkill

QuizSkill

FlashcardSkill

ObsidianSkill

NotebookLMSkill

AnkiSkill

Skills should never directly call each other.

Pipeline coordinates them.

---

# Pipeline

Pipeline should orchestrate the process.

```
Video

↓

Downloader

↓

Whisper

↓

Provider

↓

Summary

↓

Obsidian
```

Future:

```
Video

↓

Downloader

↓

Whisper

↓

Planner Agent

↓

Summary

↓

Flashcards

↓

Quiz

↓

Interview Questions

↓

Obsidian

↓

NotebookLM

↓

Anki
```

---

# Providers

Providers are interchangeable.

Initially:

OpenAI

Later:

Ollama

Claude

Gemini

Mistral

LM Studio

Switching provider should require changing only configuration.

Never business logic.

---

# Prompt Strategy

Prompts must never be hardcoded.

Store in:

```
prompts/

summary.md

quiz.md

flashcards.md

interview.md
```

Prompts should be Jinja templates.

---

# Configuration

Use Pydantic Settings.

Configuration should support:

OPENAI_API_KEY

LLM_PROVIDER

WHISPER_MODEL

OUTPUT_DIR

OBSIDIAN_PATH

NOTEBOOKLM_EXPORT

ANKI_ENDPOINT

---

# Logging

Never use print().

Use loguru.

Every stage should log:

start

finish

duration

errors

---

# Testing

Every skill must have unit tests.

Integration tests should test the whole pipeline.

---

# Coding Style

Python 3.12+

Type hints everywhere.

Docstrings.

No hardcoded paths.

No global variables.

No business logic inside CLI.

No duplicated code.

No giant classes.

---

# Future AI Agent

Eventually this project should become an autonomous AI agent.

Desired interaction:

```
Process this Kubernetes lesson.
```

Agent performs:

download

transcribe

summarize

generate notes

generate flashcards

generate quiz

save to Obsidian

export to NotebookLM

---

# Current Priority

Priority #1

Create a production-quality architecture.

Priority #2

Implement provider abstraction.

Priority #3

Integrate GPT-5.

Priority #4

Obsidian writer.

NotebookLM is intentionally postponed until the Obsidian workflow is stable.

---

# Definition of Done for Phase 1

Given a video URL

The system should:

download audio

transcribe

generate summary

generate quiz

generate flashcards

save Markdown into Obsidian

without manual intervention.

At this point Phase 1 is complete.
