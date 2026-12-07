"""Check the companion's local Markdown links, images and section references."""

import re
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$")
INLINE = re.compile(r"\]\(\s*(?:<([^>]+)>|((?:[^\s()]+|\([^()\s]*\))+))")
DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))")
HTML_TAG = re.compile(r"<(?:a|img|source)\b[^>]*>", re.I)
ATTRIBUTE = re.compile(r'\b(href|src|srcset|id|name)\s*=\s*(["\'])(.*?)\2', re.I)


def read_markdown(file):
    """Read the link forms used here, skipping fenced blocks and inline code."""
    anchors = set()
    links = []
    fence = None
    for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if fence:
            if marker and line.strip() == marker[1] and marker[1].startswith(fence):
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue

        heading = HEADING.match(line)
        if heading:
            label = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", heading[1])
            label = unescape(re.sub(r"<[^>]*>", "", label)).strip().lower()
            base = re.sub(r"[^\w -]", "", label).replace(" ", "-")
            slug = base
            suffix = 0
            while slug in anchors:
                suffix += 1
                slug = f"{base}-{suffix}"
            anchors.add(slug)

        line = re.sub(r"(`+).*?\1", "", line)
        for pattern in (INLINE, DEFINITION):
            for match in pattern.finditer(line):
                links.append((number, match[1] or match[2]))
        for tag in HTML_TAG.findall(line):
            for attribute, _, value in ATTRIBUTE.findall(tag):
                if attribute.lower() in {"name", "id"}:
                    anchors.add(unescape(value))
                elif attribute.lower() == "srcset":
                    for candidate in value.split(","):
                        parts = candidate.split()
                        if parts:
                            links.append((number, parts[0]))
                else:
                    links.append((number, value))
    return anchors, links


def link_error(file, destination, documents):
    url = urlsplit(unescape(destination))
    if url.scheme or url.netloc:
        return None
    path = unquote(url.path)
    fragment = unquote(url.fragment)
    if not path:
        target = file
    elif path.startswith("/"):
        target = (ROOT / path.lstrip("/")).resolve()
    else:
        target = (file.parent / path).resolve()
    if not target.is_relative_to(ROOT):
        return "target is outside the repository"
    if not target.exists():
        return "missing target"
    if not fragment:
        return None
    if target.is_dir():
        target = target / "README.md"
    if target.suffix.lower() == ".md":
        if target not in documents or fragment not in documents[target][0]:
            return "missing Markdown anchor"
    if target.suffix.lower() == ".pdf" and fragment.startswith("page="):
        if not re.fullmatch(r"page=[1-9]\d*", fragment):
            return "invalid PDF page number"
    return None


def main():
    documents = {
        file: read_markdown(file)
        for file in sorted(ROOT.rglob("*.md"))
        if ".git" not in file.relative_to(ROOT).parts
    }
    failures = 0
    for file, (_, links) in documents.items():
        for number, destination in links:
            error = link_error(file, destination, documents)
            if error:
                failures += 1
                print(f"{file.relative_to(ROOT)}:{number}: {error}: {destination}")
    print(f"Scanned {len(documents)} Markdown files, found {failures} broken local links.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
