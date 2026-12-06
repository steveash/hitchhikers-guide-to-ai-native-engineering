#!/usr/bin/env node
// One-time, run on YOUR machine: get a YouTube refresh token for CI.
//
//   cd video && npm ci
//   YT_CLIENT_ID=... YT_CLIENT_SECRET=... node scripts/youtube-auth.mjs
//
// The OAuth client must be a "Desktop app" client in the same Google Cloud
// project that has the YouTube Data API v3 enabled. Open the printed URL, sign
// in as the account that owns the channel (pick the channel if asked), approve,
// and the refresh token is printed. Store it as the YT_REFRESH_TOKEN repo
// secret. Set the OAuth consent screen's publishing status to "In production",
// otherwise Google expires the refresh token after 7 days.

import http from 'node:http';
import {google} from 'googleapis';

const {YT_CLIENT_ID, YT_CLIENT_SECRET} = process.env;
if (!YT_CLIENT_ID || !YT_CLIENT_SECRET) {
  console.error('Set YT_CLIENT_ID and YT_CLIENT_SECRET (from your Desktop OAuth client).');
  process.exit(2);
}

const SCOPES = [
  'https://www.googleapis.com/auth/youtube.upload', // videos.insert, thumbnails.set
  'https://www.googleapis.com/auth/youtube', // playlistItems.insert, reading the channel
];

const server = http.createServer();
server.listen(0, '127.0.0.1', () => {
  const {port} = server.address();
  const redirect = `http://127.0.0.1:${port}/callback`;
  const oauth = new google.auth.OAuth2(YT_CLIENT_ID, YT_CLIENT_SECRET, redirect);
  const url = oauth.generateAuthUrl({access_type: 'offline', prompt: 'consent', scope: SCOPES});
  console.log('\nOpen this URL in your browser and approve access:\n');
  console.log(url, '\n');

  server.on('request', async (req, res) => {
    const u = new URL(req.url, redirect);
    if (u.pathname !== '/callback') return res.writeHead(404).end();
    const code = u.searchParams.get('code');
    if (!code) {
      res.writeHead(400).end(`No code: ${u.searchParams.get('error') ?? 'unknown error'}`);
      return;
    }
    try {
      const {tokens} = await oauth.getToken(code);
      oauth.setCredentials(tokens);
      const yt = google.youtube({version: 'v3', auth: oauth});
      const me = await yt.channels.list({part: ['snippet'], mine: true});
      const ch = me.data.items?.[0];
      res.writeHead(200, {'Content-Type': 'text/plain'}).end('Done. You can close this tab and return to the terminal.');
      if (!tokens.refresh_token) {
        console.error('No refresh token returned. Revoke the app at https://myaccount.google.com/permissions and retry.');
        process.exit(1);
      }
      console.log(`Authorized for channel: ${ch ? `${ch.snippet.title} (${ch.id})` : '(no channel found!)'}`);
      console.log('\nAdd this as the YT_REFRESH_TOKEN repository secret:\n');
      console.log(tokens.refresh_token, '\n');
      process.exit(0);
    } catch (e) {
      res.writeHead(500).end(String(e));
      console.error(e);
      process.exit(1);
    }
  });
});
