# Fashion style analyser

Upload an outfit photo to find the closest match in a fashion dataset and get a written breakdown of the style.

## Run it

Add two course files that aren't included: `swift-style-embeddings.pkl` in this folder, and the sample photos in `examples/`. The pinned packages need Python 3.12 or older.

    uv run --no-project -p 3.12 --with-requirements requirements.txt python app.py

The code uses the project ID `skills-network`, which is for IBM's lab environment. To run it elsewhere, use your own watsonx project ID and API key.

The app creates a public Gradio link by default. Set `share=False` in `app.py` to turn that off.

## How it works

```mermaid
flowchart LR
    A[Outfit photo] --> B[ResNet50 vector] --> C[Closest match by cosine similarity] --> D[Item details] --> E[Llama 4 Maverick] --> F[Style breakdown]
    A --> E
```

| File | Role |
|---|---|
| `app.py` | Gradio page and overall flow |
| `models/image_processor.py` | Turns photos into vectors and finds the closest match |
| `models/llm_service.py` | Sends the photo and item details to Llama 4 Maverick |
| `utils/helpers.py` | Looks up items and formats the answer |
| `config.py` | Model and image settings |

## What came from the course

My completed version of IBM Skills Network's Style Finder lab.

Lab design and starter code: Copyright © IBM Corporation. All rights reserved. The MIT licence at the top of this repo does not cover this folder.

## Limitations and next steps

- It can only match outfits that are already in the course dataset.
- Only open the `.pkl` file from the course, because pickle files can run code when loaded.
- There are no automated tests yet.
