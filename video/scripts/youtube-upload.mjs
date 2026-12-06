#!/usr/bin/env node
// Upload a rendered episode to YouTube, add it to a playlist, set the thumbnail.
//
//   node video/scripts/youtube-upload.mjs \
//     --storyboard out/2026-W41/storyboard.json --video out/2026-W41/episode.mp4 \
//     --thumbnail out/2026-W41/thumbnail.png --privacy public \
//     --playlist PLxxxx --footer "Changelog: https://…" --result out/2026-W41/youtube.json
//
// Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (see youtube-auth.mjs).
// Writes {id, url, privacy, requestedPrivacy, playlist} to --result.

import fs from 'node:fs';
import {parseArgs} from 'node:util';
import {google} from 'googleapis';

const {values: a} = parseArgs({
  options: {
    storyboard: {type: 'string'},
    video: {type: 'string'},
    thumbnail: {type: 'string'},
    privacy: {type: 'string', default: 'public'},
    playlist: {type: 'string'},
    footer: {type: 'string', default: ''},
    result: {type: 'string'},
  },
});
for (const k of ['storyboard', 'video', 'result']) {
  if (!a[k]) {
    console.error(`--${k} is required`);
    process.exit(2);
  }
}
if (!['public', 'unlisted', 'private'].includes(a.privacy)) {
  console.error('--privacy must be public, unlisted or private');
  process.exit(2);
}
const {YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN} = process.env;
if (!YT_CLIENT_ID || !YT_CLIENT_SECRET || !YT_REFRESH_TOKEN) {
  console.error('YT_CLIENT_ID, YT_CLIENT_SECRET and YT_REFRESH_TOKEN must be set.');
  process.exit(2);
}

const sb = JSON.parse(fs.readFileSync(a.storyboard, 'utf8'));
const auth = new google.auth.OAuth2(YT_CLIENT_ID, YT_CLIENT_SECRET);
auth.setCredentials({refresh_token: YT_REFRESH_TOKEN});
const yt = google.youtube({version: 'v3', auth});

const description = [sb.description.trim(), a.footer.trim()].filter(Boolean).join('\n\n').replace(/[<>]/g, '').slice(0, 5000);

console.log(`Uploading "${sb.title}" (${(fs.statSync(a.video).size / 1e6).toFixed(1)} MB) as ${a.privacy}…`);
const res = await yt.videos.insert(
  {
    part: ['snippet', 'status'],
    notifySubscribers: a.privacy === 'public',
    requestBody: {
      snippet: {
        title: sb.title.replace(/[<>]/g, '').slice(0, 100),
        description,
        tags: sb.tags ?? [],
        categoryId: '28', // Science & Technology
        defaultLanguage: 'en',
        defaultAudioLanguage: 'en',
      },
      status: {
        privacyStatus: a.privacy,
        selfDeclaredMadeForKids: false,
        // The narration is an AI voice: disclose it.
        containsSyntheticMedia: true,
      },
    },
    media: {body: fs.createReadStream(a.video)},
  },
  {
    onUploadProgress: (() => {
      let last = 0;
      const total = fs.statSync(a.video).size;
      return (e) => {
        const pct = Math.floor((e.bytesRead / total) * 100);
        if (pct >= last + 10) console.log(`  ${(last = pct)}%`);
      };
    })(),
  },
);
const id = res.data.id;
const gotPrivacy = res.data.status?.privacyStatus;
const url = `https://www.youtube.com/watch?v=${id}`;
console.log(`Uploaded: ${url} (privacy: ${gotPrivacy})`);
if (gotPrivacy !== a.privacy) {
  console.log(
    `::warning::Requested ${a.privacy} but YouTube set ${gotPrivacy}. Until the Google Cloud project passes the YouTube API ` +
      'compliance audit, API uploads are locked to private. Publish it by hand in YouTube Studio.',
  );
}

let playlistOk = null;
if (a.playlist) {
  try {
    await yt.playlistItems.insert({
      part: ['snippet'],
      requestBody: {snippet: {playlistId: a.playlist, resourceId: {kind: 'youtube#video', videoId: id}}},
    });
    playlistOk = true;
    console.log(`Added to playlist ${a.playlist}`);
  } catch (e) {
    playlistOk = false;
    console.log(`::warning::Could not add to playlist ${a.playlist}: ${e.message}`);
  }
}

if (a.thumbnail && fs.existsSync(a.thumbnail)) {
  try {
    await yt.thumbnails.set({videoId: id, media: {mimeType: 'image/png', body: fs.createReadStream(a.thumbnail)}});
    console.log('Custom thumbnail set');
  } catch (e) {
    // Custom thumbnails need a phone-verified channel; not fatal.
    console.log(`::warning::Could not set thumbnail (is the channel verified?): ${e.message}`);
  }
}

fs.writeFileSync(
  a.result,
  JSON.stringify({id, url, privacy: gotPrivacy, requestedPrivacy: a.privacy, playlist: a.playlist ?? null, playlistOk}, null, 2),
);
