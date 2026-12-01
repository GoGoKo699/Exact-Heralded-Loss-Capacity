"""Check public learning structure and repository-relative Markdown links."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MILESTONES = ROOT / "learning" / "MILESTONES.md"


def main():
    documents = sorted(ROOT.rglob("*.md")) + [ROOT / "llms.txt"]
    broken = []
    for document in documents:
        if ".git" in document.relative_to(ROOT).parts:
            continue
        source = document.read_text(encoding="utf-8")
        source = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", source, flags=re.M | re.S)
        source = re.sub(r"\$`[^`]*`\$|`[^`\n]*`", "", source)
        for target in re.findall(r"\]\(([^()\s]+)\)", source):
            url = urlsplit(target)
            if not url.scheme and not url.netloc and url.path:
                resolved = (document.parent / unquote(url.path)).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.exists():
                    broken.append(f"{document.relative_to(ROOT)}: {target}")
    if broken:
        raise SystemExit("Broken local links:\n" + "\n".join(broken))
    rows = [int(n) for n in re.findall(r"^\|\s*(\d+)\s*\|", MILESTONES.read_text(), re.M)]
    if rows != list(range(1, 31)):
        raise SystemExit("The learning route must contain milestones 1 through 30 in order")
    print(f"Checked local links across {len(documents)} documents and 30 learning milestones")


if __name__ == "__main__":
    main()
