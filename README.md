# Vector Animation Studio

Vector Animation Studio turns a creator's request into a finished explainer Short. It is built one module at a time. Each module does one job and passes its result to the next.

The first module is the **Brief Engine**. It turns a request such as "Help me create a video" into an approved video brief, for an estimated $0.07 to $0.15 per brief. Everything runs on CPU with hosted models only: no GPU, no Colab and no local model.

## Status

| Module | State |
|---|---|
| Brief Engine | Being built |
| Templates, script, shots, assets, motion, assembly, publish | Not started |

Later modules are added as sibling folders when they are built. Empty placeholders are not created.

## What the Brief Engine does

It accepts any of these inputs and ends when the user accepts a brief:

| Input | What the engine does |
|---|---|
| Nothing ("Help me create a video") | Suggests 3 topics, then asks for topic and audience |
| A topic | Researches it with sources and works out the angle |
| A reference video, short or long | Takes structure, pacing, hook type and look; asks for a topic |
| Own footage with voice | Transcribes and watches it, then works out topic and key points |
| A mix | Reads each input separately, combines them and shows where they disagree |

A request to upload is saved in the brief as a publishing wish. Uploading belongs to a later module. Nothing is ever published without the user's own click.

## Layout

```
vector-animation-studio/
  README.md             what the Studio is, how to run it
  .env.example          key names only, never values
  core/
    ask_ai.py           Ask_AI(prompt, model_format, ...): the only path to any model
    ledger.py           model, tokens, cost and time of every call
    store.py            SQLite: brief versions and saved step results
  brief_engine/
    schema/brief.schema.json
    engine.py           runs the steps in order
    file_prep.py        FFmpeg and ffprobe
    readers.py          request, voice, footage and reference readers
    research.py         search, source opening, fact check
    writer.py           angles, judging, filling in the brief
    rules.py            checks and question choice
    edits.py            field edits, locks, out-of-date marks
    web/                one small page: inputs, questions, brief, accept
    cli.py
  tests/brief_engine/   test cases and saved results
```

Shared code lives in `core/`, outside any module's folder.

## Requirements

- Python 3, on CPU
- FFmpeg and ffprobe on the `PATH`
- A Gemini API key on a project with billing turned on
- A Groq API key

## Setup

Keys are read only from environment variables. Never commit or print a key.

```
GEMINI_API_KEY=...
GROQ_API_KEY=...
```

`.env.example` lists the key names without values.

## Running it

The code is not written yet. Run instructions will be added here with the CLI (`brief_engine/cli.py`) and the web page.

## Working rules

- One file per script, edited in place. No v2 or v3 copies.
- No mock answers and no silent fallback. A step that fails says so.
- Every model call goes through `core/ask_ai.py` and is recorded in the ledger.
- A brief asks the user before its spending passes $0.25.
