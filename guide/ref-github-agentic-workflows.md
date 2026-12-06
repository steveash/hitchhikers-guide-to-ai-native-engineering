# Tool Notes: GitHub Agentic Workflows

> **Tool notes.** This page holds facts that depend on one tool and its
> version. They go out of date faster than the chapters, so each should
> carry the version it was observed on and the date it was last checked
> against the vendor's documentation. Sections moved here in the 2026-12
> restructure have **not** been re-verified yet; treat them as of the date
> of their sources.

---

## Multi-Repo Coordination Topologies

Orgs that run agentic workflows across many repositories face a
coordination question: which repo runs the workflow, and which one
receives the output? GitHub Agentic Workflows names three topology
archetypes. Each maps to a distinct operational pattern.

**Hub-and-spoke**: each component repo runs its own workflow that
writes tracking issues to a central coordination repo via `target-repo`.
Best for: cross-component status aggregation where components already
own their own automation.
[source: docs-ghaw-multi-repo-ops, Claim 4] [settled]

**Upstream-to-downstream**: a single source repo propagates changes to
many downstream repos using `create-pull-request` with `target-repo`.
Best for: shared library updates, security patch rollouts, and standard
configuration enforcement.
[source: docs-ghaw-multi-repo-ops, Claim 5] [settled]

**Org-wide broadcast**: a single workflow creates issues in many repos
up to a configured `max` limit. Best for: policy enforcement and
announcement workflows that must reach every repo. The `max` parameter
is the blast-radius bound — without it, one workflow run can fan out
across the entire organization.
[source: docs-ghaw-multi-repo-ops, Claim 6] [settled]

### The GITHUB_TOKEN repo-scope footgun

The default `GITHUB_TOKEN` provided to GitHub Actions is scoped to the
workflow's own repository. Cross-repo *reads* fail silently — empty
results, no error — without additional authentication.

> "The default `GITHUB_TOKEN` only has access to the current repository."
> [source: docs-ghaw-multi-repo-ops, Claim 3]

A workflow that uses the GitHub toolset to scan multiple repos will
appear to succeed and return empty data. The fix is to configure a PAT,
a GitHub App installation token, or the `GH_AW_GITHUB_MCP_SERVER_TOKEN`
magic secret.
[source: docs-ghaw-multi-repo-ops, Claims 3, 9] [settled]

**Rule**: Any agentic workflow that reads from multiple repos must
configure cross-repo authentication explicitly. The default token's
silent-failure mode is the most dangerous default on the platform for
multi-repo coordination.
[source: docs-ghaw-multi-repo-ops, Claim 3] [settled]

### The PAT scope the examples show is not the scope the guidance gives

Once you fix cross-repo auth, the platform's own documentation disagrees
with itself about how wide that token should be. The feature-sync example
page says to "Create a PAT with `repo`, `contents: write`, and
`pull-requests: write` permissions, then store it as a repository secret" —
one broad token, no source/target distinction drawn.
[source: docs-ghaw-multi-repo-feature-sync, Claim 8] [settled]
The MultiRepoOps pattern page says the opposite: "If you only need to read
from one repo and write to another, scope your PAT to have read access on
the source and write access only on target repositories."
[source: docs-ghaw-multi-repo-ops, Claim 7] [settled]

The example pages optimize for a config that works on the first try; the
pattern pages optimize for least privilege. Take the working YAML from the
former and the token scope from the latter. [editorial]

**Rule**: Split cross-repo PATs by direction — read on the source repo,
write only on the targets — and treat any example page's single broad `repo`
scope as a getting-started shortcut rather than a production posture.
[source: docs-ghaw-multi-repo-ops, Claim 7;
docs-ghaw-multi-repo-feature-sync, Claim 8] [settled]

---

## Distributing Harness Improvements Across Repos

Once a team has a working harness — slash commands, hooks, agentic
workflows — the next adoption question is how to keep it consistent
across the org without forcing every repo to copy-paste from a template.

GitHub Agentic Workflows documents an enterprise pattern built around
a central `agentic-workflows` repository that consuming repos install
from with `gh aw add`:

```bash
gh aw add acme-org/agentic-workflows/ci-doctor@v1.2.0
```

The install records the source and version in the workflow's
frontmatter; `gh aw update` later fetches upstream changes using a
3-way merge that preserves local customizations.
[source: docs-ghaw-sharing-workflows, Claims 1, 3] [emerging]

### Four reference types with different update semantics

| Ref type | Example | Update behavior |
|----------|---------|-----------------|
| Exact tag | `@v1.2.0` | Never moves; explicit re-install to advance |
| Moving major | `@v1` | Tracks latest compatible release in v1.x |
| Branch | `@develop` | Follows branch HEAD; latest always |
| SHA pin | `@abc123def` | Never moves; absolute reproducibility |

[source: docs-ghaw-sharing-workflows, Claim 2] [emerging]

Production workflows should use exact tags or SHA pins. Staging can use
moving major refs to absorb compatible improvements automatically.
Branch refs are for development integration only.
[source: docs-ghaw-sharing-workflows, Claim 2] [emerging]

### `private: true` for org-internal catalogs

A workflow with `private: true` in its frontmatter cannot be installed
into external repositories. Combined with private/internal repo
visibility, this creates an org-member-only catalog: discoverable,
installable via `gh aw add` by org members, but not distributable
outside the org.
[source: docs-ghaw-sharing-workflows, Claim 4] [emerging]

**Rule**: Mark internal-only workflows `private: true` by default and
remove the marker only when intentionally distributing externally.
[source: docs-ghaw-sharing-workflows, Claim 4] [emerging]

### Commit the lock file and the import cache

`gh aw compile` resolves remote imports to exact commit SHAs in
`.lock.yml` and caches the resolved content under
`.github/aw/imports/<sha>/`. Committing both — analogous to committing
`yarn.lock` — guarantees reproducible compilation regardless of
upstream branch changes.
[source: docs-ghaw-sharing-workflows, Claim 5] [settled]

### The recommended enterprise pattern

The five-element pattern documented for at-scale adoption:

1. A central `agentic-workflows` repository housing versioned templates
   under `workflows/` and shared modules under `shared/`
2. Installation via `gh aw add <org>/agentic-workflows/<workflow>@<version>`
3. Shared modules imported via `imports:` declarations in templates
4. Version anchoring through repo tags
5. `private: true` on internal-only workflows

[source: docs-ghaw-sharing-workflows, Claim 8] [emerging]

This is the *design-time* distribution layer — how workflow definitions
are packaged and governed before they run. It complements the *runtime*
topologies (hub-and-spoke / upstream-to-downstream / broadcast) above.
Teams frequently conflate the two layers; treat them as separate
adoption decisions.
[source: docs-ghaw-sharing-workflows, Claim 8] [emerging]

---

*Sources for this chapter:
docs-ghaw-multi-repo-feature-sync,
docs-ghaw-multi-repo-ops,
docs-ghaw-sharing-workflows*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
