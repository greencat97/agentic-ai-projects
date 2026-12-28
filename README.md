# Agentic AI projects

![CI](https://github.com/greencat97/agentic-ai-projects/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Projects I've built while studying IBM's Agentic AI course: vector search, retrieval-augmented
generation (RAG) and AI agents. Each one takes a technique from the course and applies it to a
problem of my own.

## Projects

| Project | What it does | Built with |
|---|---|---|
<!-- projects:end -->

First project in progress.

## Running a project

Each folder in `projects/` is self-contained, with its own README, dependencies and tests.
You need [uv](https://docs.astral.sh/uv/).

    git clone https://github.com/greencat97/agentic-ai-projects
    cd agentic-ai-projects/projects/<project>
    uv sync
    uv run pytest

If a project needs an API key, copy its `.env.example` to `.env` and fill it in.

## Working in this repo

| Command | What it does |
|---|---|
| `make setup` | Install the pre-commit hooks, including a scan for leaked keys |
| `make new name=my-project desc="One line on what it does" stack="Chroma, LangChain"` | Start a project from `template/` and list it above |
| `make check` | Lint, type-check and test every project |

## Author

Chris · [GitHub](https://github.com/greencat97) · See also: [NEM Lakehouse](https://github.com/greencat97/nem-lakehouse)
