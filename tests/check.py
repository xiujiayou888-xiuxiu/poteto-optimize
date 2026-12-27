"""Offline package checks. Run the behavioral examples separately."""
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "poteto-optimize"
REF = SKILL / "references"
PAGES = {"intent", "performance", "correctness", "codebase", "workflows",
         "global-audit", "sources"}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return path.read_text(encoding="utf-8")


def main():
    entry = read(SKILL / "SKILL.md")
    require(entry.startswith("---\nname: poteto-optimize\ndescription: "), "Invalid metadata")
    for page in PAGES:
        require(f"(references/{page}.md)" in entry, f"Missing route: {page}")
        body = read(REF / f"{page}.md")
        require(any(len(s) > 40 and not s.startswith("#") for s in body.splitlines()),
                f"No method text: {page}")

    index = read(REF / "sources.md")
    codes = re.findall(r"^\| ([AXG]\d{2}) \|", index, re.M)
    require(len(codes) == len(set(codes)), "Duplicate reference code")
    require("X01" in codes, "Missing example reference")
    posts = re.findall(r"https://x[.]com/poteto/status/(\d+)", index)
    require(len(posts) == len(set(posts)), "Duplicate original post")
    examples = read(REF / "regression.md")
    for page, code, count in (("intent", "X44", 2), ("intent", "X47", 1),
                              ("correctness", "X45", 1), ("codebase", "X46", 1)):
        sections = read(REF / f"{page}.md").split("\n### ")[1:]
        require(sum(code in section for section in sections) >= count,
                f"{page}: incomplete methods for {code}")
        require(examples.count(f"{page} {code}") >= count,
                f"{page}: missing behavioral examples for {code}")
        row = next((line for line in index.splitlines() if line.startswith(f"| {code} |")), "")
        match = re.search(r"https://x[.]com/poteto/status/(\d+)", row)
        require(match and f"https://www.teapawt.org/poteto/status/{match[1]})" in row,
                f"{code}: missing original or inconsistent mirror")
    for path in REF.glob("*.md"):
        used = set(re.findall(r"[AXG]\d{2}", read(path)))
        missing = used - set(codes)
        require(not missing, f"{path.name}: missing {missing}")

    for path in ROOT.rglob("*.md"):
        require(read(path).count("```") % 2 == 0, f"Unbalanced Markdown fence: {path.name}")
        for href in re.findall(r"\]\(([^)]+)\)", read(path)):
            url = urlsplit(href)
            if url.scheme:
                require(url.scheme == "https" and url.hostname, f"Check URL: {href}")
            elif url.path:
                target = (path.parent / url.path).resolve()
                require(ROOT in target.parents and target.exists(), f"Broken link: {href}")

    print(f"OK: {len(PAGES)} routes, {len(codes)} source codes, local Markdown links")


if __name__ == "__main__":
    main()
