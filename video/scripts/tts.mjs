#!/usr/bin/env node
// Voice every scene of a storyboard with ElevenLabs and write render props.
//
//   ELEVENLABS_API_KEY=... node video/scripts/tts.mjs <storyboard.json>
//   node video/scripts/tts.mjs <storyboard.json> --dry   # no API: silent, estimated timings
//
// Writes video/public/episodes/<episode>/<scene>.mp3 (+ .json timing cache)
// and video/out/<episode>/props.json for `remotion render`.
//
// Env:
//   ELEVENLABS_API_KEY   required unless --dry
//   ELEVENLABS_VOICE_ID  voice to use (default: George, a premade narrator)
//   ELEVENLABS_MODEL     model id (default: eleven_v3; eleven_v4 also performs [audio tags])
//   ELEVENLABS_STABILITY optional voice_settings.stability override (0–1)

import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parseArgs} from 'node:util';
import {parseMedia} from '@remotion/media-parser';
import {nodeReader} from '@remotion/media-parser/node';

const {values: args, positionals} = parseArgs({allowPositionals: true, options: {dry: {type: 'boolean'}}});
const sbPath = positionals[0];
if (!sbPath) {
  console.error('usage: tts.mjs <storyboard.json> [--dry]');
  process.exit(2);
}

const videoDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const sb = JSON.parse(fs.readFileSync(sbPath, 'utf8'));
const audioRel = `episodes/${sb.episode}`;
const audioDir = path.join(videoDir, 'public', audioRel);
const outDir = path.join(videoDir, 'out', sb.episode);
fs.mkdirSync(audioDir, {recursive: true});
fs.mkdirSync(outDir, {recursive: true});

const KEY = process.env.ELEVENLABS_API_KEY;
const VOICE = process.env.ELEVENLABS_VOICE_ID || 'JBFqnCBsd6RMkjVDRZzb';
const MODEL = process.env.ELEVENLABS_MODEL || 'eleven_v3';
const STABILITY = process.env.ELEVENLABS_STABILITY;
if (!args.dry && !KEY) {
  console.error('ELEVENLABS_API_KEY is not set (use --dry for a silent preview).');
  process.exit(2);
}

const API = 'https://api.elevenlabs.io/v1/text-to-speech';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/** POST with retries on 429/5xx. Returns the Response (ok or a final 4xx). */
const post = async (url, body) => {
  for (let attempt = 1; ; attempt++) {
    const res = await fetch(url, {
      method: 'POST',
      headers: {'xi-api-key': KEY, 'Content-Type': 'application/json', Accept: 'application/json, audio/mpeg'},
      body: JSON.stringify(body),
    });
    if (res.ok || (res.status < 500 && res.status !== 429) || attempt >= 4) return res;
    const wait = 2000 * 2 ** attempt;
    console.warn(`  ElevenLabs ${res.status}; retrying in ${wait / 1000}s`);
    await sleep(wait);
  }
};

/** Turn character alignment into spoken words, dropping [audio tags]. */
const wordsFromAlignment = (al) => {
  const words = [];
  let cur = null;
  let inTag = false;
  al.characters.forEach((ch, i) => {
    if (ch === '[') inTag = true;
    if (inTag) {
      if (ch === ']') inTag = false;
      if (cur) (words.push(cur), (cur = null));
      return;
    }
    if (/\s/.test(ch)) {
      if (cur) (words.push(cur), (cur = null));
      return;
    }
    const s = al.character_start_times_seconds[i];
    const e = al.character_end_times_seconds[i];
    if (!cur) cur = {word: ch, start: s, end: e};
    else (cur.word += ch), (cur.end = e);
  });
  if (cur) words.push(cur);
  return words.filter((w) => /[\p{L}\p{N}]/u.test(w.word));
};

const durationOf = async (file) => {
  const {durationInSeconds} = await parseMedia({src: file, reader: nodeReader, fields: {durationInSeconds: true}, acknowledgeRemotionLicense: true});
  if (!durationInSeconds) throw new Error(`could not read duration of ${file}`);
  return durationInSeconds;
};

const voice = async (scene) => {
  const body = {text: scene.narration, model_id: MODEL};
  if (STABILITY) body.voice_settings = {stability: Number(STABILITY)};
  const mp3 = path.join(audioDir, `${scene.id}.mp3`);

  let res = await post(`${API}/${VOICE}/with-timestamps?output_format=mp3_44100_128`, body);
  if (res.ok) {
    const j = await res.json();
    fs.writeFileSync(mp3, Buffer.from(j.audio_base64, 'base64'));
    const words = j.alignment ? wordsFromAlignment(j.alignment) : [];
    return {words, durationSec: await durationOf(mp3)};
  }
  let detail = await res.text();
  if (res.status === 401 || res.status === 403) throw new Error(`ElevenLabs auth failed (${res.status}): ${detail}`);
  // Some models (eleven_v4 per parts of the docs) are offered through Text to
  // Dialogue rather than Text to Speech. A single-speaker dialogue is the same
  // thing, and that endpoint also returns timestamps. Keep it under 2,000 chars.
  if (scene.narration.length <= 2000) {
    console.warn(`  TTS with-timestamps failed (${res.status}): ${detail.slice(0, 200)} — trying text-to-dialogue`);
    const dBody = {inputs: [{text: scene.narration, voice_id: VOICE}], model_id: MODEL};
    if (STABILITY) dBody.settings = {stability: Number(STABILITY)};
    res = await post('https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', dBody);
    if (res.ok) {
      const j = await res.json();
      fs.writeFileSync(mp3, Buffer.from(j.audio_base64, 'base64'));
      const words = j.alignment ? wordsFromAlignment(j.alignment) : [];
      return {words, durationSec: await durationOf(mp3)};
    }
    detail = await res.text();
  }
  // Last resort: plain audio, no word timings (the video renders without captions).
  console.warn(`  timestamped endpoints failed (${res.status}): ${detail.slice(0, 200)} — falling back to plain TTS`);
  res = await post(`${API}/${VOICE}?output_format=mp3_44100_128`, body);
  if (!res.ok) throw new Error(`ElevenLabs TTS failed (${res.status}): ${(await res.text()).slice(0, 500)}`);
  fs.writeFileSync(mp3, Buffer.from(await res.arrayBuffer()));
  return {words: [], durationSec: await durationOf(mp3)};
};

const timings = [];
for (const scene of sb.scenes) {
  const spokenWords = scene.narration.replace(/\[[^\]]*\]/g, ' ').trim().split(/\s+/).filter(Boolean).length;
  if (args.dry) {
    timings.push({id: scene.id, audio: null, durationSec: Math.max(2.5, spokenWords / 2.6), words: []});
    continue;
  }
  // Cache keyed on everything that changes the audio, so re-runs are free.
  const hash = crypto.createHash('sha256').update(JSON.stringify([scene.narration, VOICE, MODEL, STABILITY ?? ''])).digest('hex');
  const cacheFile = path.join(audioDir, `${scene.id}.json`);
  const mp3 = path.join(audioDir, `${scene.id}.mp3`);
  let t = null;
  if (fs.existsSync(cacheFile) && fs.existsSync(mp3)) {
    const c = JSON.parse(fs.readFileSync(cacheFile, 'utf8'));
    if (c.hash === hash) t = c;
  }
  if (!t) {
    process.stdout.write(`  voicing ${scene.id} (${spokenWords} words)… `);
    t = {hash, ...(await voice(scene))};
    fs.writeFileSync(cacheFile, JSON.stringify(t));
    console.log(`${t.durationSec.toFixed(1)}s${t.words.length ? '' : ' (no word timings)'}`);
  }
  timings.push({id: scene.id, audio: `${audioRel}/${scene.id}.mp3`, durationSec: t.durationSec, words: t.words});
}

const music = fs.existsSync(path.join(videoDir, 'public', 'music', 'bed.mp3')) ? 'music/bed.mp3' : null;
const props = {storyboard: sb, timings, music};
fs.writeFileSync(path.join(outDir, 'props.json'), JSON.stringify(props));
const total = timings.reduce((a, t) => a + t.durationSec, 0);
console.log(`Wrote out/${sb.episode}/props.json — ${timings.length} scenes, ~${Math.round(total)}s of narration${music ? ', with music bed' : ''}${args.dry ? ' (dry run, silent)' : ''}`);
