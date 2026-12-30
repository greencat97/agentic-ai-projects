# Vector search with ChromaDB

Three small examples of searching by meaning: groceries, employees and books.

## Run it

No API key or extra data needed. The first run downloads a small embedding model.

    uv run --no-project --with-requirements requirements.txt python book_search.py

| Script | What it shows |
|---|---|
| `grocery_search.py` | A basic similarity search |
| `grocery_search_multi_query.py` | Several searches at once |
| `employee_search.py` | Search combined with filters for department, experience and location |
| `book_search.py` | Search combined with filters for genre and rating |

## How it works

Each script turns its records into vectors with the `all-MiniLM-L6-v2` model, stores them in ChromaDB and ranks them by cosine distance.

## What came from the course

My completed versions of IBM Skills Network labs on similarity search with ChromaDB.

Lab design and starter code: Copyright © IBM Corporation. All rights reserved. The MIT licence at the top of this repo does not cover this folder.

## Limitations and next steps

- The data is a small sample written into each script and kept in memory only.
- There are no automated tests yet.
