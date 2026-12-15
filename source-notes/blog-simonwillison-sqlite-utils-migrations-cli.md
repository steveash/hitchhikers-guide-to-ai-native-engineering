---
source_url: https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations/
source_type: blog-post
title: "sqlite-utils migrations, for repeatably applying schema changes to a SQLite database (Advent Day 10)"
author: Simon Willison
date_published: 2026-12-10
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5621"
---

# sqlite-utils migrations, for repeatably applying schema changes to a SQLite database (Advent Day 10)

> A short link-blog post announcing sqlite-utils 4.3's CLI for recording schema changes as migrations; the substance lives in the linked docs, which describe a record-then-dry-run-validate workflow whose guardrails are directly relevant to agent-driven schema changes.

## Source Context

- **Type**: blog-post (link-blog entry; the post itself is ~4 sentences plus a YouTube video demo, which was not watched). To meet the extraction bar, this note also draws on the two pages the post links: the sqlite-utils 4.3 changelog and the "Database migrations" docs page (`https://sqlite-utils.datasette.io/en/stable/migrations.html`). Claims below are marked by which origin they come from.
- **Author credibility**: Simon Willison is creator/maintainer of sqlite-utils; the docs are first-party.
- **Scope**: Covers the 4.3 additions (`--record`, `create-migration`, `--dry-run`, `MigrationsFile`). The post says nothing about AI/agents; any agent relevance is our inference. Does not cover the 4.0 design (see existing notes).

## Extracted Claims

### Claim 1: sqlite-utils 4.3 adds CLI commands that record schema changes as a migrations.py file for application to other copies of a database
- **Evidence**: First-party post plus changelog entry; video demo (not reviewed).
- **Confidence**: settled (verifiable release fact)
- **Quote**: "I added database migrations to sqlite-utils in version 4 in July, then today I extended them to add CLI commands for creating new migrations in version 4.3."
- **Our assessment**: Straightforward feature announcement; the post's written text offers nothing beyond this and the video description.

### Claim 2: Schema-changing CLI commands can emit the equivalent Python API call as a migration instead of mutating the database
- **Evidence**: Docs and changelog, with example generated code.
- **Confidence**: settled (documented behavior)
- **Quote**: "Instead of changing the database, the command adds the equivalent Python API call to migrations.py as a new migration, after checking it against the database in a dry run."
- **Our assessment**: Turns an ad-hoc exploratory command into a reviewable, committable artifact. This "act in a recorded form rather than directly" shape is the pattern that fits agent workflows, but the source does not make that argument.

### Claim 3: Recorded migrations are validated by dry run before the file is written, and a failure leaves the file unchanged
- **Evidence**: Docs page, "Recording commands as migrations".
- **Confidence**: settled
- **Quote**: "If anything fails the command exits with an error and the file is left unchanged."
- **Our assessment**: A cheap deterministic gate on generated changes (all pending migrations plus the new one are applied in a rolled-back transaction). Good example of verification built into the tool rather than relying on reviewer attention.

### Claim 4: `migrate --dry-run` applies pending migrations in a transaction that is rolled back, and is intended as a CI check
- **Evidence**: Docs "Dry runs"; changelog.
- **Confidence**: settled
- **Quote**: "The command exits with an error if any migration fails, which makes it useful as a check in continuous integration."
- **Our assessment**: Supports using dry-run as a backpressure/verification step for agent-authored migrations.

### Claim 5: Dry runs are explicitly not a complete safety net; the docs enumerate their limits
- **Evidence**: Docs list: external side effects happen for real; separate connections not covered; write lock held and full work done; non-transactional migrations are skipped.
- **Confidence**: settled
- **Quote**: "Anything a migration does outside of SQLite, such as writing a file or calling a web service, happens for real."
- **Our assessment**: Candid limits statement is valuable: a passing dry run proves schema applicability, not absence of side effects. Relevant when treating a green check as sufficient for agent-written code.

### Claim 6: Transaction misuse inside a dry run is blocked mechanically via a SQLite authorizer rather than by convention
- **Evidence**: Docs "Dry runs".
- **Confidence**: settled
- **Quote**: "any attempt by a migration to BEGIN, COMMIT or ROLLBACK - including calling db.conn.commit() - is blocked using a SQLite authorizer"
- **Our assessment**: An example of enforcing an invariant in the runtime instead of in instructions.

### Claim 7: Each migration runs in its own transaction with its applied-record, so failures roll back cleanly and retry from a clean state
- **Evidence**: Docs "Migrations and transactions".
- **Confidence**: settled
- **Quote**: "If a migration function raises an exception, everything it did is rolled back, no record is written and the migration stays pending"
- **Our assessment**: Makes re-running after a failed attempt safe (idempotent), a property that matters for agent retry loops.

### Claim 8: Appending to an already-shipped migration is unsafe; the tool warns and docs say to start a new migration
- **Evidence**: Docs "Adding several steps to one migration".
- **Confidence**: settled
- **Quote**: "databases that have already applied it will never receive the new step."
- **Our assessment**: A concrete immutability rule for applied history; also the tool errors if a recorded name already appears as applied. Agents editing migration files need this rule stated explicitly.

### Claim 9: `create-migration --from-schema` bootstraps migrations for an existing database and self-validates two ways
- **Evidence**: Docs "Bootstrapping from an existing database".
- **Confidence**: settled
- **Quote**: "it is dry run against the source database, where it must not change the schema, and it is applied to an empty in-memory database, where it must recreate the schema exactly."
- **Our assessment**: Round-trip validation (no-op on source, exact recreation on empty) is a good template for verifying generated artifacts.

### Claim 10: `migrate` no longer discovers migrations.py in dot-directories, node_modules or virtualenvs
- **Evidence**: Changelog and docs.
- **Confidence**: settled
- **Quote**: "so files belonging to installed packages are not picked up"
- **Our assessment**: Minor; shows autodiscovery hazards that matter in repos agents scan.

## Concrete Artifacts

From the sqlite-utils docs (Recording commands as migrations):

```
sqlite-utils create-table creatures.db creatures id integer name text --pk id -R
sqlite-utils add-column creatures.db creatures weight float -R
sqlite-utils migrate creatures.db
```

Generated file:

```python
from sqlite_utils import Migrations
migrations = Migrations("creatures")

@migrations()
def create_table_creatures(db):
    db.table("creatures").create({"id": "INTEGER", "name": "TEXT"}, pk="id")

@migrations()
def add_column_creatures_weight(db):
    db.table("creatures").add_column("weight", "float")
```

## Cross-References

- **Corroborates**: `blog-simonwillison-sqlite-utils-40rc1.md` Claim 2 and `blog-simonwillison-sqlite-utils-40-stable.md` Claim 2 (forward-only migrations). 4.3 keeps that design; its safety story is dry-run rather than rollback, consistent with the earlier "copy the database file" rollback advice.
- **Contradicts**: none found.
- **Extends**: `blog-simonwillison-sqlite-utils-40-stable.md` (4.0 migrations feature set) with the 4.3 CLI workflow.
- **Novel**: Record-and-validate CLI flow; dry-run with authorizer-enforced limits; documented limits of dry runs.

## Guide Impact

- No chapter currently mentions sqlite-utils, and the post itself has no AI content. Recommendation: no direct guide change. If a chapter on verification gates / backpressure for agent-generated changes wants a small-scale example, the Claims 3, 5 and 9 pattern (generate artifact, validate by rolled-back dry run, state the dry run's limits) could be cited, as a tool-design illustration rather than evidence about agents.

## Extraction Notes

- The post is a link-blog stub; the YouTube demo (https://www.youtube.com/watch?v=cHWTj4e5B2Q) was not watched. Substantive claims come from the linked changelog and migrations docs, fetched 2026-12-15. All quotes were copied from those pages or the post.
- Agent relevance is our inference; the source never mentions agents. Low novelty relative to the existing 4.0 notes, hence confidence `emerging`.
