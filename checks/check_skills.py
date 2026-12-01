import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)")


def check_skill(directory: Path) -> None:
    skill = directory / "SKILL.md"
    if not skill.is_file():
        raise ValueError("missing SKILL.md")

    content = skill.read_text(encoding="utf-8")
    delimiter, rest = content.split("\n", 1)
    metadata, end, body = rest.partition("\n---\n")
    if delimiter != "---" or not end or not body.strip():
        raise ValueError("expected YAML frontmatter and a Markdown body")

    fields = yaml.safe_load(metadata)
    if not isinstance(fields, dict):
        raise ValueError("frontmatter must be a YAML mapping")

    name = fields.get("name")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        raise ValueError("name must use lowercase letters, digits, and single hyphens")
    if name != directory.name:
        raise ValueError("name must match its folder")

    description = fields.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must contain 1 to 1024 characters")

    if fields.get("license") != "MIT":
        raise ValueError("new first-party skills must declare the repository license")


def main() -> None:
    errors = []
    directories = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    if not directories:
        errors.append("skills: no skill directories found")

    for directory in directories:
        try:
            check_skill(directory)
        except (ValueError, yaml.YAMLError) as error:
            errors.append(f"{directory.relative_to(ROOT)}: {error}")

    documents = sorted(
        [*ROOT.glob("*.md"), *(ROOT / "examples").glob("*.md"),
         *(ROOT / "checks").glob("*.md"), *(ROOT / "skills").rglob("*.md")]
    )
    for document in documents:
        for href in LINK.findall(document.read_text(encoding="utf-8")):
            target = urlsplit(href)
            if target.scheme or target.netloc or not target.path:
                continue
            path = (document.parent / unquote(target.path)).resolve()
            if not path.is_relative_to(ROOT) or not path.exists():
                errors.append(f"{document.relative_to(ROOT)}: broken local link {href}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(directories)} skills and local links in {len(documents)} Markdown files.")


if __name__ == "__main__":
    main()
