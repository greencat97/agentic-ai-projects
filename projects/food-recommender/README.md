# Food recommender

Finds dishes by meaning rather than exact words, with filters for cuisine and calories, and a chatbot that explains its recommendations.

## Run it

Put the course's `FoodDataSet.json` in this folder (it isn't included), then:

    uv run --no-project --with-requirements requirements.txt python interactive_search.py

| Script | What it does |
|---|---|
| `interactive_search.py` | Search from the command line |
| `advanced_search.py` | Search with cuisine and calorie filters |
| `enhanced_rag_chatbot.py` | Chatbot that recommends dishes and compares two searches. Needs watsonx |

The code uses the project ID `skills-network`, which is for IBM's lab environment. To run it elsewhere, use your own watsonx project ID and API key.

## How it works

```mermaid
flowchart LR
    A[Food data] --> B[MiniLM embeddings] --> C[(ChromaDB)]
    Q[Your question] --> C
    C --> D[Top 3 matches] --> E[IBM Granite] --> F[Recommendation]
```

`shared_functions.py` loads the data, builds the ChromaDB collection and runs the searches. The chatbot passes the closest matches to IBM Granite, so its answer is based on real entries in the data. This is retrieval-augmented generation (RAG).

## What came from the course

My completed version of an IBM Skills Network lab on food search and RAG.

Lab design and starter code: Copyright © IBM Corporation. All rights reserved. The MIT licence at the top of this repo does not cover this folder.

## Limitations and next steps

- The dataset has to be added by hand.
- The chatbot sets `verify = False` for its watsonx connection. Change it to `True` before using a real API key.
- There are no automated tests yet.
