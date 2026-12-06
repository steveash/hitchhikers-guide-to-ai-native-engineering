#!/usr/bin/env node
// Join several storyboards (e.g. one per guide chapter) into one episode.
//
//   node video/scripts/combine.mjs --episode guide-tour --title "…" --out out/guide-tour/storyboard.json \
//     specials/guide-tour/00-intro.json specials/guide-tour/01-principles.json …
//
// Scene ids are prefixed with the part number so they stay unique, and each
// scene's `section` is set to its part's `label` (shown in the top bar, with a
// tick on the progress bar where each part starts). Title, description, tags
// and thumbnail come from the first part unless overridden.

import fs from 'node:fs';
import path from 'node:path';
import {parseArgs} from 'node:util';

const {values: a, positionals: parts} = parseArgs({
  allowPositionals: true,
  options: {episode: {type: 'string'}, title: {type: 'string'}, out: {type: 'string'}},
});
if (!a.episode || !a.out || parts.length === 0) {
  console.error('usage: combine.mjs --episode ID --out FILE [--title T] part1.json part2.json …');
  process.exit(2);
}
const boards = parts.map((p) => JSON.parse(fs.readFileSync(p, 'utf8')));
const first = boards[0];
const combined = {
  episode: a.episode,
  kind: 'overview',
  label: first.label,
  title: a.title ?? first.title,
  description: first.description,
  tags: first.tags,
  thumbnail: first.thumbnail,
  scenes: boards.flatMap((b, i) =>
    b.scenes.map((s) => ({...s, id: `p${String(i).padStart(2, '0')}-${s.id}`, section: b.label ?? s.section})),
  ),
};
fs.mkdirSync(path.dirname(a.out), {recursive: true});
fs.writeFileSync(a.out, JSON.stringify(combined, null, 2) + '\n');
const words = combined.scenes.reduce((n, s) => n + s.narration.replace(/\[[^\]]*\]/g, ' ').trim().split(/\s+/).length, 0);
console.log(`Wrote ${a.out}: ${boards.length} parts, ${combined.scenes.length} scenes, ${words} spoken words (~${(words / 150).toFixed(1)} min)`);
