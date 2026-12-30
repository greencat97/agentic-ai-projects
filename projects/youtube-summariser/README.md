# YouTube summariser

Summarises a YouTube video from its transcript and answers questions about it.

## Run it

    uv run --no-project --with-requirements requirements.txt python ytbot.py

Then open <http://localhost:7860>. The code uses the project ID `skills-network`, which is for IBM's lab environment. To run it elsewhere, use your own watsonx project ID and API key.

## How it works

```mermaid
flowchart LR
    A[Video link] --> B[Transcript] --> C[IBM Granite] --> D[Summary]
    B --> E[Chunks] --> F[(FAISS)] --> G[Relevant parts] --> H[IBM Granite] --> I[Answer]
```

The summary uses the whole transcript. For questions, the transcript is split into chunks and only the most relevant ones are sent to IBM Granite.

## What came from the course

My completed version of an IBM Skills Network lab on a YouTube summariser.

Lab design and starter code: Copyright © IBM Corporation. All rights reserved. The MIT licence at the top of this repo does not cover this folder.

## Limitations and next steps

- After one video is loaded, questions keep using its transcript until you press Summarize on a new link.
- Links must start with `https://www.youtube.com/watch?v=`, so short `youtu.be` links don't work.
- There are no automated tests yet.
