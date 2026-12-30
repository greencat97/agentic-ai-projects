# Agentic AI projects

![CI](https://github.com/greencat97/agentic-ai-projects/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Projects I've completed while studying IBM's Agentic AI course: vector search, retrieval-augmented
generation (RAG), speech and image models. They are guided labs, and each folder has its own README.

## Projects

| Project | What it does | Built with |
|---|---|---|
| [Food recommender](projects/food-recommender) | Finds dishes by meaning, cuisine and calories, with a chatbot | ChromaDB, IBM Granite |
| [AI meeting assistant](projects/meeting-assistant) | Turns a recording into minutes and a task list | Whisper, IBM Granite, LangChain, Gradio |
| [Fashion style analyser](projects/style-finder) | Matches an outfit photo and describes the style | ResNet50, Llama 4 Maverick, Gradio |
| [YouTube summariser](projects/youtube-summariser) | Summarises a video and answers questions about it | LangChain, FAISS, IBM Granite, Gradio |
| [Vector search](projects/vector-search) | Searches groceries, employees and books by meaning | ChromaDB, Sentence Transformers |
<!-- projects:end -->

Smaller exercises are in [notebooks](notebooks).

## Running a project

Each folder in `projects/` is self-contained, with its own README and dependencies.
You need [uv](https://docs.astral.sh/uv/). For example:

    git clone https://github.com/greencat97/agentic-ai-projects
    cd agentic-ai-projects/projects/vector-search
    uv run --no-project --with-requirements requirements.txt python book_search.py

Some projects also need a watsonx account or a course dataset. Their READMEs say which.

## Working in this repo

| Command | What it does |
|---|---|
| `make setup` | Install the pre-commit hooks, including a scan for leaked keys |
| `make new name=my-project desc="One line on what it does" stack="Chroma, LangChain"` | Start a project from `template/` and list it above |
| `make check` | Check the repo scripts, and lint, type-check and test projects made from `template/` |

## Licence

The MIT licence covers the repo setup and my own work. The lab designs and starter code in
`projects/` and `notebooks/` are Copyright © IBM Corporation. All rights reserved.

## Author

Chris · [GitHub](https://github.com/greencat97) · See also: [NEM Lakehouse](https://github.com/greencat97/nem-lakehouse)
