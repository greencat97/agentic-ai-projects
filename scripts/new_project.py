"""Start a new project from template/ and list it in the README."""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "<!-- projects:end -->"
PLACEHOLDER_LINE = "First project in progress.\n\n"


def create(root: Path, name: str, desc: str, stack: str) -> Path:
    """Copy the template to projects/<name>, fill in its placeholders and update the README."""
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", name):
        raise ValueError("name must be lowercase words joined by hyphens, e.g. book-search")
    if not desc:
        raise ValueError('add a one-line description: desc="What it does"')
    if any(c in desc + stack for c in '|"\\\n'):
        raise ValueError("desc and stack can't contain | \" \\ or line breaks")
    target = root / "projects" / name
    if target.exists():
        raise ValueError(f"projects/{name} already exists")

    readme = root / "README.md"
    text = readme.read_text()
    if MARKER not in text:
        raise ValueError(f"README.md has lost its {MARKER} line")

    package = name.replace("-", "_")
    ignore = shutil.ignore_patterns(".venv", "__pycache__", ".*_cache", ".DS_Store")
    shutil.copytree(root / "template", target, ignore=ignore)
    (target / "src" / "__package__").rename(target / "src" / package)
    values = {"__name__": name, "__package__": package, "__desc__": desc}
    for path in target.rglob("*"):
        if path.is_file():
            content = path.read_text()
            for key, value in values.items():
                content = content.replace("{{" + key + "}}", value)
            path.write_text(content)

    row = f"| [{name}](projects/{name}) | {desc} | {stack} |\n"
    readme.write_text(text.replace(MARKER, row + MARKER).replace(PLACEHOLDER_LINE, ""))
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--desc", default="")
    parser.add_argument("--stack", default="")
    args = parser.parse_args()
    try:
        target = create(ROOT, args.name, args.desc, args.stack)
    except ValueError as error:
        sys.exit(f"Error: {error}")
    subprocess.run(["uv", "lock"], cwd=target, check=True)
    print(f"Created {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
