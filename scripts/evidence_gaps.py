"""List explicit evidence gaps for Smith to compare with the current batch."""

import re
import sys
from pathlib import Path

import check_chapter_source_cap as cap

GAP = re.compile(
    r"\b(?:no (?:source )?notes?\b|(?:not|missing) (?:yet )?(?:in|from) (?:the|our) corpus\b|"
    r"(?:the|our) corpus (?:has no|lacks|does not (?:contain|include))\b|"
    r"(?:only |relayed |reaches us )?second[- ]hand\b)", re.I
)


def passages(text):
    heading = ""
    paragraph = []
    fenced = False
    for line_no, line in enumerate([*text.splitlines(), ""], 1):
        boundary = not line.strip() or line.startswith("#") or line.lstrip().startswith("```")
        if boundary and paragraph:
            words = " ".join(paragraph)
            if GAP.search(words):
                yield start, heading, words
            paragraph.clear()
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and line.startswith("#"):
            heading = line.lstrip("# ").strip()
        elif not fenced and not boundary:
            if not paragraph:
                start = line_no
            paragraph.append(line.strip())


def terms(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def identifiers(path):
    note = path.read_text()
    title = re.search(r"^title: (.+)$", note, re.M)
    names = path.stem + " " + (title[1] if title else "")
    words = terms(names)
    stop = set("a an the in on at of and or for by how to with from is are using".split())
    phrases = {(left, right) for left, right in zip(words, words[1:])
               if left not in stop and right not in stop}
    phrases.difference_update({("claude", "code"), ("source", "note"), ("coding", "agents")})
    return set(words), phrases


def main(paths):
    notes = {path: identifiers(path) for path in paths}
    for page in cap.all_chapters():
        if page.stem == "no-longer-recommended":
            continue
        for line, heading, words in passages(page.read_text()):
            # Source slugs and citation boilerplate are not names in the reader's prose.
            prose = re.sub(r"\[source:[^\]]+\]", "", heading + " " + words)
            tokens = terms(prose)
            pairs = set(zip(tokens, tokens[1:]))
            acronyms = {s.lower() for s in re.findall(r"\b[A-Z][A-Z0-9]{2,}\b", prose)}
            matches = [p.stem for p, (names, phrases) in notes.items()
                       if names & acronyms or phrases & pairs]
            if matches or not paths:
                print(f"{page.relative_to(cap.REPO_ROOT)}:{line} — {heading}")
                if matches:
                    print("Candidate notes: " + ", ".join(matches))
                print(words + "\n")


if __name__ == "__main__":
    main([Path(arg) for arg in sys.argv[1:]])
