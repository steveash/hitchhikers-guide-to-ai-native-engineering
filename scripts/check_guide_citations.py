"""Validate every source marker in the given guide pages against its source note."""

import re
import sys
from functools import lru_cache
from pathlib import Path

from check_chapter_source_cap import CITATION_RE, SOURCE_NOTES_DIR, collect_source_note_names

RANK = {"anecdotal": 1, "emerging": 2, "settled": 3}


@lru_cache(maxsize=None)
def sections(slug):
    text = (SOURCE_NOTES_DIR / (slug + ".md")).read_text()
    return [(m[1], m[2]) for m in re.finditer(
        r"^#{1,6}\s+([^\n]+)\n(.*?)(?=^#{1,6}\s|\Z)", text, re.M | re.S)]


def check_locator(slug, locator, grade):
    for heading, body in sections(slug):
        if not re.match(re.escape(locator) + r"\b", heading, re.I):
            continue
        match = re.search(r"\*\*Confidence\*\*:\s*[*\[]*(\w+)", body)
        if match and match[1] in RANK and RANK.get(grade, 0) > RANK[match[1]]:
            return f"{slug}, {locator} is graded {match[1]}, cited as {grade}"
        return None
    return f"{slug} has no section {locator!r}"


def issues(body, grade, known):
    slug = kind = None
    body = " ".join(body.split())
    body = re.sub(r"\s+and (?=Concrete Artifacts\b)", ";", body)
    body = re.sub(r"([-\w]+) \((Claims? [^()]*)\)", r"\1, \2", body)
    for token in re.split(r"[,;]", body):
        token = token.strip()
        if token in known:
            slug, kind = token, None
            continue
        if not slug:
            yield f"unknown source {token!r}"
            continue
        token = re.sub(r"\s*\([^()]*\)$", "", token)
        numbered = re.fullmatch(r"(Claim|Lesson|Linked Source|Failure Mode)s? (.+)", token)
        if numbered:
            kind, token = numbered.groups()
        if kind and re.fullmatch(r"\d+[a-z]", token):
            error = check_locator(slug, f"{kind} {token}", grade)
            if error:
                yield error
            continue
        if kind and re.fullmatch(r"\d+(?:(?:\s*(?:and|&|[-–])\s*)\d+)*", token):
            for group in re.split(r"\s*(?:and|&)\s*", token):
                ends = list(map(int, re.split("[-–]", group)))
                if ends[-1] < ends[0] or ends[-1] - ends[0] >= len(sections(slug)):
                    yield f"invalid range {group}"
                    continue
                for number in range(ends[0], ends[-1] + 1):
                    error = check_locator(slug, f"{kind} {number}", grade)
                    if error:
                        yield error
            continue
        kind = None
        error = check_locator(slug, token, grade)
        if error:
            yield error


def check(text, known):
    for marker in re.finditer(r"\[source:", text):
        match = CITATION_RE.match(text, marker.start())
        if not match or "[source:" in match[1]:
            yield marker.start(), "missing or invalid citation body or grade"
            continue
        for error in issues(match[1], match[2], known):
            yield marker.start(), error


def main(paths):
    known = collect_source_note_names()
    count = errors = 0
    for path in paths:
        text = Path(path).read_text()
        count += text.count("[source:")
        for offset, error in check(text, known):
            line = text.count("\n", 0, offset) + 1
            print(f"{path}:{line}: {error}")
            errors += 1
    print(f"{count} source markers, {errors} errors")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
