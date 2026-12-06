#!/usr/bin/env node
// Render the episode video and its thumbnail from out/<episode>/props.json.
//
//   node video/scripts/render.mjs <episode> [--scale 0.5]
//
// Produces video/out/<episode>/episode.mp4 and thumbnail.png.

import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parseArgs} from 'node:util';

const {values: args, positionals} = parseArgs({allowPositionals: true, options: {scale: {type: 'string'}}});
const episode = positionals[0];
if (!episode) {
  console.error('usage: render.mjs <episode> [--scale 0.5]');
  process.exit(2);
}
const videoDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const outDir = path.join(videoDir, 'out', episode);
const props = path.join(outDir, 'props.json');
if (!fs.existsSync(props)) {
  console.error(`${props} not found — run tts.mjs first.`);
  process.exit(2);
}

// The logo lives once in the repo, for the README; the scenes load it from public/.
fs.copyFileSync(path.join(videoDir, '..', 'docs', 'hitchhikers-guide-to-ai-native_small.png'), path.join(videoDir, 'public', 'logo.png'));

const remotion = (...a) =>
  execFileSync(path.join(videoDir, 'node_modules', '.bin', 'remotion'), a, {cwd: videoDir, stdio: 'inherit'});
const scale = args.scale ? [`--scale=${args.scale}`] : [];

remotion('render', 'src/index.ts', 'Episode', path.join(outDir, 'episode.mp4'), `--props=${props}`, ...scale);
remotion('still', 'src/index.ts', 'Thumbnail', path.join(outDir, 'thumbnail.png'), `--props=${props}`);
console.log(`Rendered ${path.relative(process.cwd(), outDir)}/episode.mp4 and thumbnail.png`);
