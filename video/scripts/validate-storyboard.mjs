#!/usr/bin/env node
// Validate a Bard storyboard against the schema in agents/BARD.md.
//
//   node video/scripts/validate-storyboard.mjs <storyboard.json> [--kind weekly] [--episode 2026-W41]
//
// Prints every problem (not just the first) so the Bard can fix them in one
// pass, and exits 1 if there were any.

import fs from 'node:fs';
import {parseArgs} from 'node:util';

const {values: args, positionals} = parseArgs({
  allowPositionals: true,
  options: {kind: {type: 'string'}, episode: {type: 'string'}},
});
const file = positionals[0];
if (!file) {
  console.error('usage: validate-storyboard.mjs <storyboard.json> [--kind K] [--episode E]');
  process.exit(2);
}

const errors = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);

let sb;
try {
  sb = JSON.parse(fs.readFileSync(file, 'utf8'));
} catch (e) {
  console.error(`INVALID: ${file} is not valid JSON: ${e.message}`);
  process.exit(1);
}

const STATUSES = ['settled', 'emerging', 'anecdotal', 'stale', 'editorial', 'new', 'removed'];
// overview = one chapter segment of a multi-part tour (see combine.mjs).
const WORD_BUDGET = {weekly: [60, 650], monthly: [120, 760], overview: [40, 450]};

const str = (where, v, max, {optional = false} = {}) => {
  if (v === undefined && optional) return;
  if (typeof v !== 'string' || !v.trim()) return err(where, 'must be a non-empty string');
  if (max && v.length > max) err(where, `is ${v.length} chars; max ${max} (it must fit on screen)`);
  if (/\[[a-z ]+\]/i.test(v) && !where.endsWith('.narration') && !/before|after/.test(where))
    err(where, 'contains an [audio tag]; tags belong only in narration');
};
const int = (where, v, min = 0) => {
  if (!Number.isInteger(v) || v < min) err(where, `must be an integer >= ${min}`);
};
const arr = (where, v, min, max) => {
  if (!Array.isArray(v)) return err(where, 'must be an array') ?? false;
  if (v.length < min || v.length > max) err(where, `must have ${min}–${max} entries (has ${v.length})`);
  return true;
};

const spoken = (s) => s.replace(/\[[^\]]*\]/g, ' ').trim();
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '');
const cueFound = (narration, cue) => {
  const words = spoken(narration).split(/\s+/).map(norm).filter(Boolean);
  const parts = cue.split(/\s+/).map(norm).filter(Boolean);
  if (!parts.length) return false;
  for (let i = 0; i + parts.length <= words.length; i++) {
    if (parts.every((p, j) => words[i + j] === p || (p.length >= 3 && words[i + j].startsWith(p)))) return true;
  }
  return false;
};
const cue = (where, scene, c) => {
  if (c === undefined) return;
  if (typeof c !== 'string' || !c.trim()) return err(where, 'cue must be a non-empty string');
  if (!cueFound(scene.narration ?? '', c)) err(where, `cue "${c}" is not spoken in this scene's narration`);
};

// ------------------------------------------------------------------ top level

if (!['weekly', 'monthly', 'overview'].includes(sb.kind)) err('kind', 'must be "weekly", "monthly" or "overview"');
str('label', sb.label, 40, {optional: true});
if (args.kind && sb.kind !== args.kind) err('kind', `expected "${args.kind}"`);
if (args.episode && sb.episode !== args.episode) err('episode', `expected "${args.episode}"`);
str('title', sb.title, 100);
if (/[<>]/.test(sb.title ?? '')) err('title', 'YouTube rejects < and > in titles');
str('description', sb.description, 4500);
if (/[<>]/.test(sb.description ?? '')) err('description', 'YouTube rejects < and > in descriptions');
if (sb.tags !== undefined) {
  if (!Array.isArray(sb.tags) || sb.tags.some((t) => typeof t !== 'string')) err('tags', 'must be an array of strings');
  else if (sb.tags.join(',').length > 450) err('tags', 'combined length must stay under 450 chars');
}
if (!sb.thumbnail || typeof sb.thumbnail !== 'object') err('thumbnail', 'is required');
else {
  str('thumbnail.kicker', sb.thumbnail.kicker, 24);
  str('thumbnail.headline', sb.thumbnail.headline, 42);
  str('thumbnail.emoji', sb.thumbnail.emoji, 8, {optional: true});
}

// --------------------------------------------------------------------- scenes

// Overview parts can be short (an outro part is just two scenes).
if (arr('scenes', sb.scenes, sb.kind === 'overview' ? 1 : 4, 22)) {
  const ids = new Set();
  let words = 0;
  sb.scenes.forEach((s, i) => {
    const w = `scenes[${i}]${s?.id ? ` (${s.id})` : ''}`;
    if (!s || typeof s !== 'object') return err(w, 'must be an object');
    if (typeof s.id !== 'string' || !/^[a-z0-9][a-z0-9-]*$/.test(s.id)) err(`${w}.id`, 'must be a lowercase slug');
    else if (ids.has(s.id)) err(`${w}.id`, 'is duplicated');
    else ids.add(s.id);
    str(`${w}.narration`, s.narration, 4500);
    if (typeof s.narration === 'string') {
      const n = spoken(s.narration).split(/\s+/).filter(Boolean).length;
      words += n;
      if (n < 4) err(`${w}.narration`, 'needs at least 4 spoken words');
      if (n > 140) err(`${w}.narration`, `has ${n} spoken words; split scenes over 140 words`);
      if (/<break|<speak|<phoneme/i.test(s.narration)) err(`${w}.narration`, 'SSML is not supported; use audio tags and punctuation');
    }
    const v = s.visual;
    if (!v || typeof v !== 'object') return err(`${w}.visual`, 'is required');
    const at = `${w}.visual`;
    switch (v.type) {
      case 'cold_open':
        str(`${at}.headline`, v.headline, 60);
        str(`${at}.subline`, v.subline, 70, {optional: true});
        str(`${at}.emoji`, v.emoji, 8, {optional: true});
        break;
      case 'title_card':
        str(`${at}.kicker`, v.kicker, 24);
        str(`${at}.title`, v.title, 48);
        str(`${at}.subtitle`, v.subtitle, 70, {optional: true});
        if (v.logo !== undefined && typeof v.logo !== 'boolean') err(`${at}.logo`, 'must be true or false');
        break;
      case 'chapter_map':
        str(`${at}.caption`, v.caption, 50, {optional: true});
        if (arr(`${at}.chapters`, v.chapters, 1, 9))
          v.chapters.forEach((c, j) => {
            str(`${at}.chapters[${j}].title`, c?.title, 28);
            int(`${at}.chapters[${j}].changes`, c?.changes);
            str(`${at}.chapters[${j}].note`, c?.note, 26, {optional: true});
            str(`${at}.chapters[${j}].badge`, c?.badge, 4, {optional: true});
          });
        break;
      case 'claim_shift':
        str(`${at}.caption`, v.caption, 50, {optional: true});
        if (arr(`${at}.shifts`, v.shifts, 1, 5))
          v.shifts.forEach((sh, j) => {
            const sw = `${at}.shifts[${j}]`;
            if (!STATUSES.includes(sh?.from)) err(`${sw}.from`, `must be one of ${STATUSES.join(', ')}`);
            if (!STATUSES.includes(sh?.to)) err(`${sw}.to`, `must be one of ${STATUSES.join(', ')}`);
            if (sh?.from === sh?.to) err(sw, 'from and to must differ');
            int(`${sw}.count`, sh?.count, 1);
            str(`${sw}.label`, sh?.label, 40, {optional: true});
            cue(`${sw}.cue`, s, sh?.cue);
          });
        break;
      case 'before_after':
        str(`${at}.chapter`, v.chapter, 40);
        str(`${at}.label`, v.label, 50, {optional: true});
        str(`${at}.before`, v.before, 320);
        str(`${at}.after`, v.after, 320);
        str(`${at}.beforeTag`, v.beforeTag, 14, {optional: true});
        str(`${at}.afterTag`, v.afterTag, 14, {optional: true});
        break;
      case 'bullets':
        str(`${at}.heading`, v.heading, 50);
        if (arr(`${at}.items`, v.items, 1, 6))
          v.items.forEach((it, j) => {
            str(`${at}.items[${j}].text`, it?.text, 70);
            str(`${at}.items[${j}].icon`, it?.icon, 8, {optional: true});
            cue(`${at}.items[${j}].cue`, s, it?.cue);
          });
        break;
      case 'big_number':
        if (typeof v.value !== 'number' || !Number.isFinite(v.value) || v.value < 0 || v.value > 999999)
          err(`${at}.value`, 'must be a number between 0 and 999999');
        str(`${at}.prefix`, v.prefix, 3, {optional: true});
        str(`${at}.suffix`, v.suffix, 3, {optional: true});
        str(`${at}.label`, v.label, 50);
        str(`${at}.sublabel`, v.sublabel, 70, {optional: true});
        break;
      case 'flow_diagram': {
        str(`${at}.title`, v.title, 50, {optional: true});
        const nodeIds = new Set();
        if (arr(`${at}.nodes`, v.nodes, 2, 8))
          v.nodes.forEach((n, j) => {
            if (typeof n?.id !== 'string' || !n.id) err(`${at}.nodes[${j}].id`, 'is required');
            else nodeIds.add(n.id);
            str(`${at}.nodes[${j}].label`, n?.label, 32);
            str(`${at}.nodes[${j}].icon`, n?.icon, 8, {optional: true});
            cue(`${at}.nodes[${j}].cue`, s, n?.cue);
          });
        if (arr(`${at}.edges`, v.edges, 1, 12))
          v.edges.forEach((e, j) => {
            if (!nodeIds.has(e?.from)) err(`${at}.edges[${j}].from`, `unknown node "${e?.from}"`);
            if (!nodeIds.has(e?.to)) err(`${at}.edges[${j}].to`, `unknown node "${e?.to}"`);
            str(`${at}.edges[${j}].label`, e?.label, 16, {optional: true});
          });
        break;
      }
      case 'quote':
        str(`${at}.text`, v.text, 180);
        str(`${at}.attribution`, v.attribution, 60);
        break;
      case 'outro':
        str(`${at}.headline`, v.headline, 32);
        if (v.items !== undefined && arr(`${at}.items`, v.items, 0, 4))
          v.items.forEach((it, j) => str(`${at}.items[${j}]`, it, 28));
        str(`${at}.signoff`, v.signoff, 60, {optional: true});
        break;
      default:
        err(`${at}.type`, `unknown visual type "${v.type}"`);
    }
  });

  const first = sb.scenes[0]?.visual?.type;
  const last = sb.scenes[sb.scenes.length - 1]?.visual?.type;
  if (!['cold_open', 'title_card'].includes(first) && sb.kind !== 'overview') err('scenes[0]', 'must be a cold_open or title_card');
  if (last !== 'outro' && sb.kind !== 'overview') err(`scenes[${sb.scenes.length - 1}]`, 'must be an outro');
  const budget = WORD_BUDGET[sb.kind];
  if (budget && (words < budget[0] || words > budget[1]))
    err('scenes', `total spoken words ${words} outside the ${sb.kind} budget ${budget[0]}–${budget[1]}`);
  if (!errors.length) console.log(`OK: ${file} — ${sb.scenes.length} scenes, ${words} spoken words (~${Math.round((words / 150) * 60)}s)`);
}

if (errors.length) {
  console.error(`INVALID: ${file} has ${errors.length} problem(s):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}
