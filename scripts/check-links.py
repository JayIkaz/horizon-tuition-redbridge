#!/usr/bin/env python3
"""Check every relative link and asset reference in the site's HTML, and
confirm CNAME is still a bare domain.

Catches the exact failure mode that has broken this site before: an upload
that flattens folders, renames duplicate files, or overwrites CNAME with
HTML (see docs/open-items.md).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML_FILES = sorted(ROOT.rglob("*.html"))

# href="..." or src="..." in an HTML attribute.
ATTR_RE = re.compile(r'(?:href|src)="([^"]*)"')


def is_checkable(target: str) -> bool:
    if not target or target.startswith("#"):
        return False
    if target.startswith(("http://", "https://", "//", "mailto:", "tel:", "javascript:", "data:")):
        return False
    return True


def resolve(html_file: pathlib.Path, target: str) -> pathlib.Path:
    path = target.split("#", 1)[0].split("?", 1)[0]
    if path.startswith("/"):
        return ROOT / path.lstrip("/")
    return (html_file.parent / path).resolve()


def check_cname() -> list[str]:
    cname = ROOT / "CNAME"
    if not cname.exists():
        return ["CNAME is missing."]
    raw = cname.read_text(encoding="utf-8")
    content = raw.strip()
    if not content:
        return ["CNAME is empty."]
    if "\n" in content or "<" in content or " " in content:
        return [f"CNAME does not look like a single bare domain: {content!r}"]
    if not re.fullmatch(r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content):
        return [f"CNAME does not look like a domain: {content!r}"]
    return []


def main() -> int:
    problems = []

    for html_file in HTML_FILES:
        try:
            text = html_file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problems.append(f"{html_file.relative_to(ROOT)}: could not be read as UTF-8")
            continue
        for match in ATTR_RE.finditer(text):
            target = match.group(1)
            if not is_checkable(target):
                continue
            resolved = resolve(html_file, target)
            if resolved.is_dir():
                resolved = resolved / "index.html"
            if not resolved.exists():
                try:
                    shown = resolved.relative_to(ROOT)
                except ValueError:
                    shown = resolved
                problems.append(f"{html_file.relative_to(ROOT)}: '{target}' -> {shown} does not exist")

    problems.extend(check_cname())

    if problems:
        print(f"{len(problems)} problem(s) found:\n")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print(f"Checked {len(HTML_FILES)} HTML files and CNAME. No problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
