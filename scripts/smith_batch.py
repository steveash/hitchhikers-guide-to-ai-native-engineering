"""Route a Smith batch and verify a deliberate no-change outcome."""

import argparse
import json
from pathlib import Path

import check_chapter_source_cap as cap


def route(notes):
    paths = {Path(note).stem: note for note in notes}
    routes = {note: [] for note in notes}
    for page in cap.all_chapters():
        for slug in cap.extract_unique_sources(page.read_text(), paths.keys()):
            routes[paths[slug]].append(page.relative_to(cap.REPO_ROOT).as_posix())
    return routes


def validate_no_change(notes, reasons):
    if not isinstance(reasons, dict) or set(reasons) != set(notes):
        raise ValueError("No-change decisions must cover exactly the input note paths")
    for note, reason in reasons.items():
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"Missing no-change reason for {note}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["route", "validate"])
    parser.add_argument("file", type=Path)
    parser.add_argument("notes", nargs="+")
    args = parser.parse_args()
    if args.action == "route":
        routes = route(args.notes)
        args.file.write_text(json.dumps(routes, indent=2))
        print(" ".join(sorted({page for pages in routes.values() for page in pages})))
    else:
        reasons = json.loads(args.file.read_text())
        validate_no_change(args.notes, reasons)
        print(json.dumps(reasons, indent=2))


if __name__ == "__main__":
    main()
