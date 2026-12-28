"""Tests for scripts/new_project.py."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from new_project import create  # noqa: E402


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    shutil.copytree(ROOT / "template", tmp_path / "template")
    (tmp_path / "projects").mkdir()
    (tmp_path / "README.md").write_text("| a |\n<!-- projects:end -->\n")
    return tmp_path


def test_creates_project_and_lists_it(repo: Path) -> None:
    target = create(repo, "book-search", "Finds books by meaning", "Chroma")
    assert (target / "src" / "book_search" / "__init__.py").exists()
    assert not any("{{" in p.read_text() for p in target.rglob("*") if p.is_file())
    readme = (repo / "README.md").read_text()
    assert "| [book-search](projects/book-search) | Finds books by meaning | Chroma |" in readme


@pytest.mark.parametrize("name", ["", "Book Search", "../escape", "book_search"])
def test_rejects_bad_names(repo: Path, name: str) -> None:
    with pytest.raises(ValueError, match="lowercase"):
        create(repo, name, "desc", "")


def test_refuses_to_overwrite(repo: Path) -> None:
    create(repo, "book-search", "desc", "")
    with pytest.raises(ValueError, match="already exists"):
        create(repo, "book-search", "desc", "")
