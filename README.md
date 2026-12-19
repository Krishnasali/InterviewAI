# InterviewAI

[![Verify](https://github.com/Krishnasali/InterviewAI/actions/workflows/verify.yml/badge.svg)](https://github.com/Krishnasali/InterviewAI/actions/workflows/verify.yml) · Python 3.12 · FastAPI · React · TypeScript

Practice a technical explanation and see exactly which concepts you covered.

![InterviewAI desktop dashboard](docs/desktop.png)

[Mobile screenshot](docs/mobile.png) · [Sample metrics](preview.svg)

## Try the workflow

Pick a machine learning, backend, data engineering or behavioral question. Replace the example answer and run the review. Each check shows the phrase that earned credit. Changing the question keeps the current text so it can be revised.

The built-in coach checks normalized token sequences against a transparent four-part rubric. This can miss paraphrases and reward technically incorrect sentences. Use it for self-practice only. The optional AI coach uses the machine learning question and sends your typed response to the configured endpoint.

Dictation requires microphone permission and browser support for speech recognition. Depending on the browser, audio may be processed by a speech provider. Typed answers work without microphone access.

### Optional language model

Choose the AI mode only when you intend to share the relevant text with a configured endpoint. Set `LLM_URL` to the complete OpenAI-compatible chat completions URL and `LLM_MODEL` to a model served there. Supply `LLM_KEY` through the process environment if required. A local endpoint such as `http://127.0.0.1:11434/v1/chat/completions` can keep inference on your machine. Do not commit credentials. The default mode works without these settings.

## How it works

```mermaid
flowchart LR
  A["Select question"] --> B["Match rubric evidence"] --> C["Suggest another attempt"]
```

[Analysis engine](engine.py) · [HTTP API](app.py) · [Dashboard](web/src/main.tsx) · [Domain tests](test_engine.py)

## Start with Docker

Run from the project root. Open [the dashboard](http://127.0.0.1:8000) and use the sample input first.

```sh
docker build -t interviewai .
docker run --rm -p 127.0.0.1:8000:8000 interviewai
```

The single container uses SQLite for recent activity. For persistent PostgreSQL history, set a local, URL-safe `DB_PASSWORD` in your environment or an untracked `.env` file and run `docker compose up --build`. Remember to stop the standalone container first. The activity table stores mode and timestamp only.

## Native development

 Use Python 3.12 and Node.js 22. Create and activate a virtual environment before installing dependencies.

```sh
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux and macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
npm --prefix web install
npm --prefix web run build
python -m uvicorn app:app --reload
```

Open [interactive API docs](http://127.0.0.1:8000/docs). Try `GET /api/demo`, then submit a multipart request to `POST /api/analyze`. The fields are `mode`, `query` and optional `files`. The allowed modes are **Machine learning**, **Data engineering**, **Backend**, **Behavioral**, **AI coach**. The upload limit is 16 MiB total. Reset restores the sample. Download JSON for analysis or print the report to PDF.

## Verification

Run `python -m unittest -v` from the repository root. GitHub Actions checks the Python suite, compiles the frontend, submits the sample in Chrome at desktop and mobile sizes and tests the JSON export. Download **dashboard-previews** from a successful [workflow run](https://github.com/Krishnasali/InterviewAI/actions) for browser screenshots. The screenshots show the synthetic example in Chrome.

This is a single-user portfolio project. Run it locally with trusted inputs. It has no user authentication or multi-tenant isolation. The demo is for learning and evaluation.

Maintained by [Krishna Sali](https://github.com/Krishnasali) · Developed with AI assistance.
