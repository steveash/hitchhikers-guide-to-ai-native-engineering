# Guide tour: brief for chapter segments

A one-off, roughly ten-minute video tour of the whole guide: "The Hitchhiker's
Guide to AI-Native Engineering in ten minutes". It is made of parts that are
rendered together as one episode (`video/scripts/combine.mjs`):

| Part | File | Spoken words |
|---|---|---|
| Intro | `00-intro.json` | ~120 |
| One per chapter | `01-principles.json` … `07-security.json` | **150–180 each** |
| Outro | `99-outro.json` | ~60 |

Total: about 1,400 words, or roughly ten minutes with transitions.

Follow [`agents/BARD.md`](../../../agents/BARD.md) for the narrator persona,
audio tags, scene catalog, accuracy rules and JSON format, **with these
differences**.

## Audience: has NOT read the guide

The viewer is a smart software engineer who uses (or is curious about) AI coding
agents and would rather watch ten fun minutes than read 56,000 words. They don't
know the guide's vocabulary yet. Explain terms in passing ("a harness, meaning
everything around the model: your CLAUDE.md, rules, hooks and commands").

Each chapter segment answers three questions: **what is this chapter about, what
are its two or three most important ideas, and what should I actually do
differently on Monday?**

## Choosing what to cover

- Pick the **2–4 ideas that matter most**. Prefer what the chapter itself
  emphasizes (headings, the opening summary, rules and checklists) and claims
  tagged `[settled]` or `[emerging]`. Avoid ideas that rest only on `[stale]` or
  `[anecdotal]` claims, or say so ("one practitioner reports…").
- **Concrete beats abstract.** Name the actual rule, number or technique ("kill
  criteria: three failed attempts and you hand it back") rather than "the
  chapter discusses persistence".
- Numbers must appear in the chapter text. Simple arithmetic on them is fine.

## Segment shape

- `kind: "overview"`, `episode` as given, `label: "Chapter N · Title"` (40 chars
  max; it shows in the top bar during the segment). Use the chapter's own
  number: Principles is chapter 0.
- **5–8 scenes.** The first is a `title_card` (kicker "Chapter N", title = the
  chapter name, subtitle = a one-line hook). Its narration is a short bridge
  into the chapter, like "Chapter three: Verification. Here's the uncomfortable
  truth…". Don't greet the viewer again; they've been watching since the intro.
- **The last scene is a takeaway, not an `outro`**: a `bullets` "Try this
  Monday" list, or a `quote`. Only the final part of the tour has an outro.
- **At least one explanatory visual per chapter**: a `flow_diagram` for a
  process or architecture, or a `before_after` with
  `"beforeTag": "Instead of", "afterTag": "Do this"` for a practice change. A
  `big_number` for a striking figure. Vary types; never two `bullets` in a row.
- Don't use `claim_shift` or `chapter_map` (those belong to the changelog
  episodes and the intro).
- Fill in `title`, `description`, `tags` and `thumbnail` too (the validator
  requires them), but they're only used from the intro part.
- One good joke per chapter is plenty. Keep the energy up: the viewer can leave
  any time.

## Output and validation

Write the JSON to the path you were given, then run:

```
node video/scripts/validate-storyboard.mjs <path> --kind overview --episode guide-tour
```

Fix everything it reports until it prints OK. Then check the spoken word count
it prints: aim for 150–180.
