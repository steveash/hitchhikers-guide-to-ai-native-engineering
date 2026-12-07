# Guide tour: brief for chapter segments

A one-off video tour of the whole guide, about thirteen minutes long: "The
Hitchhiker's Guide to AI-Native Engineering in 13 Minutes". It is made of
parts rendered together as one episode (`video/scripts/combine.mjs`). The guide
has **13 chapters in four parts**; Part II is ordered by the **autonomy ladder**
(attended session, then delegated task, then several agents, then a pipeline).

| Part | File | Spoken words |
|---|---|---|
| Intro: what the guide is, the badges, the four parts, the autonomy ladder | `00-intro.json` | ~170 |
| **Part I · Foundations** | `01-principles` `02-harness` `03-context` `04-guardrails` | 95–125 each |
| **Part II · Ways of working** | `05-interactive-sessions` `06-delegation` `07-multi-agent` `08-software-factories` | 95–125 each |
| **Part III · Assurance** | `09-verification` `10-evals` `11-security` | 95–125 each |
| **Part IV · In an organisation** | `12-economics` `13-teams` | 95–125 each |
| Outro: the one-line summary, tool notes, the withdrawn-advice log | `99-outro.json` | ~80 |

That totals about 1,650 words, roughly thirteen minutes with transitions. **The
per-chapter budget is tight. Stay inside it.** Thirteen chapters at
two hundred words would be a twenty-minute video.

Follow [`agents/BARD.md`](../../../agents/BARD.md) for the narrator persona,
audio tags, scene catalog, accuracy rules and JSON format, **with these
differences**.

## Audience: has NOT read the guide

The viewer is a smart software engineer who uses AI coding agents, or is curious
about them, and would rather watch thirteen fun minutes than read the guide.
They don't know its vocabulary yet. Explain terms in passing: "a harness,
meaning everything around the model".

Each chapter segment answers: **what is this chapter about, what are its one to
three most important ideas, and what should I do differently on Monday?**

## Choosing what to cover

- Pick **one to three ideas**: what the chapter itself emphasizes. Look at its
  opening summary, its **Rule:** lines, checklists and summary tables. Prefer
  claims tagged `[settled]` or `[emerging]`. If an idea rests only on
  `[anecdotal]` or `[stale]` claims, avoid it or say so ("one team reports…").
- **Concrete beats abstract.** Name the actual rule, number or technique.
- **Version-specific tool facts** (a settings key, a token count, a command
  name) live in the `ref-*` tool-notes pages, not the chapters. Keep the
  narration on the durable principle; mention a tool only as an example.
- Numbers must appear in the chapter text. Simple arithmetic on them is fine.
- Chapters have **no numbers**. Refer to them by title ("the Delegation
  chapter"), and to parts by name ("Part two, Ways of working").

## Segment shape

- `kind: "overview"`, `episode: "guide-tour"`, `label: "Part <I–IV> · <short
  chapter name>"` (40 characters max; it shows in the top bar). Example:
  `"Part II · Delegation"`.
- **4–6 scenes.** The first is a `title_card`:
  - `kicker`: the part name ("Foundations", "Ways of working", "Assurance",
    "In an organisation")
  - `title`: a short chapter name ("Delegation", "Multi-Agent Work",
    "Software Factories")
  - `subtitle`: a one-line hook
- Its narration bridges in, in one short sentence. **The first chapter of each
  part** also announces the part ("Part two: ways of working. Time to climb
  the ladder."). The others just name the chapter. Don't greet the viewer:
  they've been watching since the intro.
- **The last scene is a short takeaway**, not an `outro`: a `bullets` "Try
  this Monday" list of 2–3 items, or a `quote`. Vary it; not every chapter
  needs a Monday list. Only the final part of the tour has an outro.
- **At least one explanatory visual per chapter**: a `flow_diagram` for a
  process or architecture, or a `before_after` with
  `"beforeTag": "Instead of", "afterTag": "Do this"` for a practice change.
  A `big_number` for a striking figure. Never two `bullets` in a row.
- Don't use `claim_shift` or `chapter_map`; those belong to the changelog
  episodes and the intro.
- Fill in `title`, `description`, `tags` and `thumbnail` too (the validator
  requires them); only the intro's are used.
- At most one joke per chapter. Keep the energy up.

## Output and validation

Write the JSON to the path you were given, then run:

```
node video/scripts/validate-storyboard.mjs <path> --kind overview --episode guide-tour
```

Fix everything it reports until it prints OK, and check that the spoken word
count is 95–125.
