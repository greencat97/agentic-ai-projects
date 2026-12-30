# AI meeting assistant

Turns a meeting recording into written minutes and a task list you can download.

## Run it

You need [ffmpeg](https://ffmpeg.org) installed to read audio files.

    uv run --no-project --with-requirements requirements.txt python speech_analyzer.py

Then upload a recording on the local web page it prints. The code uses the project ID `skills-network`, which is for IBM's lab environment. To run it elsewhere, use your own watsonx project ID and API key.

| Script | What it does |
|---|---|
| `speech_analyzer.py` | The full app |
| `speech2text_app.py` | Transcription only, no API key needed |
| `simple_speech2text.py` | Transcribes a file named `sample-meeting.wav` |
| `simple_llm.py`, `hello.py` | Small first tests of watsonx and Gradio |

## How it works

```mermaid
flowchart LR
    A[Recording] --> B[Whisper] --> C[Transcript] --> D[Granite tidies financial terms] --> E[Granite writes minutes] --> F[Minutes and tasks]
```

Whisper runs on your own machine. The transcript then goes to IBM Granite twice: once to correct financial terms, such as "401k" to "401(k) retirement savings plan", and once through a LangChain pipeline that writes the minutes.

## What came from the course

My completed version of an IBM Skills Network lab on an AI-powered meeting assistant.

Lab design and starter code: Copyright © IBM Corporation. All rights reserved. The MIT licence at the top of this repo does not cover this folder.

## Limitations and next steps

- The Whisper model is reloaded for every recording, which is slow.
- The terminology step is written for finance meetings.
- There are no automated tests yet.
