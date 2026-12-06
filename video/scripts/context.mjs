#!/usr/bin/env node
// Build the Bard's input bundle for one episode.
//
//   node video/scripts/context.mjs --kind weekly  --episode 2026-W41
//   node video/scripts/context.mjs --kind monthly --episode 2026-10
//
// Writes video/out/<episode>/context.md (what the Bard reads),
// context.json (machine-readable summary) and guide.diff (full diff).
// Run from anywhere inside the repo. Exits 3 if there is nothing to cover.

import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {parseArgs} from 'node:util';

const {values: args} = parseArgs({
  options: {kind: {type: 'string'}, episode: {type: 'string'}, out: {type: 'string'}},
});
const kind = args.kind;
const episode = args.episode;
if (!['weekly', 'monthly'].includes(kind) || !episode) {
  console.error('usage: context.mjs --kind weekly|monthly --episode <2026-W41|2026-10>');
  process.exit(2);
}

const git = (...a) =>
  execFileSync('git', a, {encoding: 'utf8', maxBuffer: 256 * 1024 * 1024, stdio: ['ignore', 'pipe', 'pipe']});
const root = git('rev-parse', '--show-toplevel').trim();
const outDir = path.resolve(args.out ?? path.join(root, 'video', 'out', episode));
fs.mkdirSync(outDir, {recursive: true});

// ------------------------------------------------------------ changelog reports

const parseReport = (file) => {
  const text = fs.readFileSync(file, 'utf8');
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!m) throw new Error(`${file}: no front matter`);
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^(\w+):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim();
  }
  return {file: path.relative(root, file), week: fm.week, generated: fm.generated, from: fm.from_commit, to: fm.to_commit, body: m[2].trim()};
};

const changelogDir = path.join(root, 'changelog');
const allReports = fs
  .readdirSync(changelogDir)
  .filter((f) => /^\d{4}-W\d{2}\.md$/.test(f))
  .sort()
  .map((f) => parseReport(path.join(changelogDir, f)));

let reports;
if (kind === 'weekly') {
  reports = allReports.filter((r) => r.week === episode || path.basename(r.file, '.md') === episode);
} else {
  if (!/^\d{4}-\d{2}$/.test(episode)) throw new Error('monthly episode must look like 2026-10');
  reports = allReports.filter((r) => (r.generated ?? '').startsWith(episode));
}
if (reports.length === 0) {
  console.error(`No changelog report(s) for ${kind} episode ${episode} — nothing to cover.`);
  process.exit(3);
}
const from = reports[0].from;
const to = reports[reports.length - 1].to;

// ------------------------------------------------------------------- guide diff

const diff = git('diff', from, to, '--', 'guide/*.md', ':(exclude)guide/SOURCES.md');
fs.writeFileSync(path.join(outDir, 'guide.diff'), diff);

const titleAt = (rev, file) => {
  try {
    const src = git('show', `${rev}:${file}`);
    const h1 = src.split('\n').find((l) => /^# \S/.test(l));
    return h1 ? h1.slice(2).trim() : path.basename(file, '.md');
  } catch {
    return null; // file absent at rev
  }
};
const chapterFiles = git('ls-tree', '--name-only', to, 'guide/')
  .split('\n')
  .filter((f) => /^guide\/\d\d-.*\.md$/.test(f));
const chapters = chapterFiles.map((f) => ({file: f, title: titleAt(to, f), isNew: titleAt(from, f) === null}));

// ------------------------------------------------- per-chapter change analysis

const STATUS = /\[(settled|emerging|anecdotal|stale|editorial)\]/g;
const strip = (l) => l.replace(STATUS, '').replace(/\s+/g, ' ').trim();
const tags = (l) => [...l.matchAll(STATUS)].map((m) => m[1]);

const perChapter = {};
let cur = null;
let removed = [];
let added = [];
const flushHunk = () => {
  if (!cur) return;
  const c = perChapter[cur];
  // Pair lines whose text is identical apart from evidence tags: those are
  // pure re-grades (claim moved between buckets, wording unchanged).
  const pool = added.map((l) => ({l, key: strip(l), used: false}));
  for (const r of removed) {
    const key = strip(r);
    const match = key && pool.find((a) => !a.used && a.key === key);
    if (match) {
      match.used = true;
      const before = tags(r);
      const after = tags(match.l);
      before.forEach((b, i) => {
        const a = after[i];
        if (a && a !== b) c.regrades[`${b}->${a}`] = (c.regrades[`${b}->${a}`] ?? 0) + 1;
      });
    } else {
      c.linesRemoved++;
      for (const t of tags(r)) c.tagsRemoved[t] = (c.tagsRemoved[t] ?? 0) + 1;
    }
  }
  for (const a of pool.filter((p) => !p.used)) {
    c.linesAdded++;
    for (const t of tags(a.l)) c.tagsAdded[t] = (c.tagsAdded[t] ?? 0) + 1;
  }
  removed = [];
  added = [];
};
for (const line of diff.split('\n')) {
  const f = line.match(/^diff --git a\/(\S+) b\/(\S+)/);
  if (f) {
    flushHunk();
    cur = f[2];
    perChapter[cur] ??= {linesAdded: 0, linesRemoved: 0, regrades: {}, tagsAdded: {}, tagsRemoved: {}, newHeadings: []};
    continue;
  }
  if (line.startsWith('@@')) {
    flushHunk();
    continue;
  }
  if (!cur || line.startsWith('+++') || line.startsWith('---')) continue;
  if (line.startsWith('-')) removed.push(line.slice(1));
  else if (line.startsWith('+')) {
    added.push(line.slice(1));
    const h = line.slice(1).match(/^(#{2,3}) (.+)/);
    if (h) perChapter[cur].newHeadings.push(h[2].trim());
  }
}
flushHunk();

const totals = {regrades: {}, linesAdded: 0, linesRemoved: 0};
for (const c of Object.values(perChapter)) {
  totals.linesAdded += c.linesAdded;
  totals.linesRemoved += c.linesRemoved;
  for (const [k, n] of Object.entries(c.regrades)) totals.regrades[k] = (totals.regrades[k] ?? 0) + n;
}

// -------------------------------------------------------- previous episodes

const episodesDir = path.join(root, 'video', 'episodes');
const previous = fs.existsSync(episodesDir)
  ? fs
      .readdirSync(episodesDir)
      .filter((f) => f.endsWith('.json'))
      .map((f) => JSON.parse(fs.readFileSync(path.join(episodesDir, f), 'utf8')))
      .filter((e) => e.storyboard?.kind === kind && e.storyboard.episode < episode)
      .sort((a, b) => (a.storyboard.episode < b.storyboard.episode ? -1 : 1))
      .slice(-1)
  : [];

// ------------------------------------------------------------------- outputs

const summary = {
  kind,
  episode,
  from_commit: from,
  to_commit: to,
  reports: reports.map(({file, week, generated}) => ({file, week, generated})),
  chapters: chapters.map((c) => ({
    ...c,
    changed: Boolean(perChapter[c.file]),
    ...(perChapter[c.file] ?? {}),
  })),
  totals,
  diff_bytes: Buffer.byteLength(diff),
};
fs.writeFileSync(path.join(outDir, 'context.json'), JSON.stringify(summary, null, 2));

const fmt = (o) =>
  Object.entries(o)
    .map(([k, n]) => `${k}: ${n}`)
    .join(', ') || 'none';
const md = [];
md.push(`# Bard context — ${kind} episode ${episode}`, '');
md.push(`- Commit range: \`${from}..${to}\``);
md.push(`- Changelog report(s): ${reports.map((r) => `\`${r.file}\``).join(', ')}`);
md.push(`- Full guide diff (SOURCES.md excluded): \`${path.relative(root, path.join(outDir, 'guide.diff'))}\` (${summary.diff_bytes} bytes)`);
md.push('');
md.push('## Changelog report(s) — the editorial summary of what changed', '');
for (const r of reports) md.push(`### ${r.week} (generated ${r.generated})`, '', r.body, '');
md.push('## Measured changes per chapter (computed from the diff — use these numbers, do not invent others)', '');
md.push('Re-grades are lines whose wording is unchanged and only the evidence tag moved (`from->to: count`).', '');
for (const c of summary.chapters) {
  if (!c.changed) {
    md.push(`- **${c.title}** (\`${c.file}\`): unchanged`);
    continue;
  }
  md.push(
    `- **${c.title}** (\`${c.file}\`)${c.isNew ? ' — NEW CHAPTER' : ''}: +${c.linesAdded}/-${c.linesRemoved} lines with real wording changes; re-grades: ${fmt(c.regrades)}` +
      (c.newHeadings.length ? `; headings added/edited: ${c.newHeadings.map((h) => `"${h}"`).join(', ')}` : ''),
  );
}
md.push('', `**Totals:** +${totals.linesAdded}/-${totals.linesRemoved} reworded lines; re-grades: ${fmt(totals.regrades)}`, '');
if (previous.length) {
  const p = previous[0];
  md.push('## Previous episode (for continuity — callbacks welcome, repetition not)', '');
  md.push(`- ${p.storyboard.episode}: "${p.storyboard.title}"${p.youtube?.url ? ` — ${p.youtube.url}` : ''}`);
  md.push(`- Scenes: ${p.storyboard.scenes.map((s) => s.id).join(', ')}`, '');
}
fs.writeFileSync(path.join(outDir, 'context.md'), md.join('\n') + '\n');

console.log(`Wrote ${path.relative(root, outDir)}/context.md (${reports.length} report(s), ${summary.diff_bytes} diff bytes)`);
