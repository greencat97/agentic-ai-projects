.PHONY: setup new check

setup:
	uvx pre-commit install

new:
	@uv run --no-project python scripts/new_project.py "$(name)" --desc "$(desc)" --stack "$(stack)"

check:
	uvx ruff@0.17.6 check scripts tests
	uvx ruff@0.17.6 format --check scripts tests
	uv run --no-project --with pytest pytest tests
	@set -e; for p in projects/*/; do \
		[ -f "$$p/pyproject.toml" ] || continue; \
		echo "== $$p"; \
		(cd "$$p" && uv sync --locked && uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest); \
	done
