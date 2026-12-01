"""Check local inline Markdown destinations. Read-only; no dependencies."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^`{3,}|^~{3,}")


def check(root):
    root = Path(root).resolve()
    failures = []
    checked = 0
    for source in sorted(root.rglob("*.md")):
        if any(p.startswith(".") or p == "node_modules"
               for p in source.relative_to(root).parts):
            continue
        fenced = False
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                destination = match.group(1).strip("<>")
                url = urlsplit(destination)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (root / unquote(url.path).lstrip("/")
                          if url.path.startswith("/")
                          else source.parent / unquote(url.path))
                checked += 1
                if not target.exists():
                    failures.append(f"{source.relative_to(root)}:{number}: {destination}")
    return checked, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("root must be an existing directory")
    try:
        checked, failures = check(args.root)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Cannot finish link check: {error}")
        return 2
    for failure in failures:
        print(f"MISSING {failure}")
    print(f"{checked} local destinations checked; {len(failures)} missing.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
