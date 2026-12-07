# Bard: "what's new" videos

Every guide changelog becomes a short, narrated, animated catch-up video on
YouTube: one per weekly report, plus a monthly roll-up. Everything runs in
GitHub Actions ([`bard-video.yml`](../.github/workflows/bard-video.yml)); nothing
runs on a personal machine after the one-time setup below.

```
Herald release (weekly) ─┐
1st of month (monthly) ──┴─► context.mjs ──► Bard (Claude) ──► validate ──► tts.mjs ──► render.mjs ──► [youtube env] ──► YouTube + playlist
                             changelog +      storyboard.json    schema +     ElevenLabs   Remotion      approval gate      release asset
                             guide diff +                         cues         voice +      MP4 +         (optional)         video/episodes/<ep>.json
                             measured stats                                    word timings thumbnail
```

| Piece | What it does |
|---|---|
| [`agents/BARD.md`](../agents/BARD.md) | The Bard's role: audience, voice, episode structure, scene catalog, accuracy rules |
| `scripts/context.mjs` | Collects the changelog report(s) and guide diff for an episode, and measures per-chapter changes (re-grades, reworded lines) so the Bard never guesses at numbers |
| `scripts/validate-storyboard.mjs` | Schema, on-screen text limits, word budget, and checks that every animation cue is actually spoken |
| `scripts/tts.mjs` | ElevenLabs narration per scene with word timestamps (drives captions and cue timing); caches by content hash |
| `scripts/render.mjs` | Remotion render of `episode.mp4` (1080p30 H.264) and `thumbnail.png` |
| `scripts/youtube-upload.mjs` | Upload, playlist, thumbnail; warns if YouTube forced the video private |
| `scripts/youtube-auth.mjs` | One-time helper to mint the YouTube refresh token |
| `src/` | The Remotion project: ten scene types, the mascot narrator, captions, transitions. Palette, fonts and the mascot follow the logo (`docs/hitchhikers-guide-to-ai-native_small.png`, copied to `public/logo.png` by `render.mjs`) |
| `episodes/` | One JSON record per published episode (storyboard + YouTube id), committed by the workflow |

## One-time setup

### 1. ElevenLabs

```bash
gh secret set ELEVENLABS_API_KEY            # paste the key
gh variable set ELEVENLABS_VOICE_ID --body <voice id>   # optional; default is "George"
```

Pick a voice in the ElevenLabs Voice Library that sounds like a fun, upbeat
narrator, and copy its voice ID. The model defaults to `eleven_v3`, which performs
the `[laughs]`/`[whispers]` tags the Bard writes. Override it with the
`ELEVENLABS_MODEL` variable. If a model doesn't support word timestamps, the
script falls back to plain audio and the video renders without captions.

### 2. Google Cloud and YouTube

1. **Project + API.** In Google Cloud Console, create (or pick) a project and
   enable **YouTube Data API v3**.
2. **OAuth consent screen.** User type *External*. Add the scopes
   `.../auth/youtube.upload` and `.../auth/youtube`. Then set **Publishing
   status → In production**. In *Testing*, Google expires refresh tokens after 7
   days and uploads silently stop working a week later. You don't need Google
   verification to authorize your own account: on the warning screen choose
   *Advanced → Go to (app)*.
3. **OAuth client.** *Credentials → Create credentials → OAuth client ID →
   Desktop app.* Note the client ID and secret.
4. **Refresh token** (on your machine, once):
   ```bash
   cd video && npm ci
   YT_CLIENT_ID=... YT_CLIENT_SECRET=... node scripts/youtube-auth.mjs
   ```
   Open the URL and sign in as the channel owner. It prints the channel it
   authorized and the refresh token.
5. **Secrets:**
   ```bash
   gh secret set YT_CLIENT_ID
   gh secret set YT_CLIENT_SECRET
   gh secret set YT_REFRESH_TOKEN
   ```
6. **Playlists.** Create two playlists on the channel (e.g. "Weekly catch-up"
   and "Monthly roll-up"). The ID is the `list=PL…` part of each playlist URL.
   ```bash
   gh variable set YT_PLAYLIST_WEEKLY  --body PL...
   gh variable set YT_PLAYLIST_MONTHLY --body PL...
   ```
7. **Compliance audit (important).** YouTube locks every video uploaded by an
   *unaudited* API project to **private**, whatever privacy the upload asks
   for. Submit the [YouTube API Services audit form](https://support.google.com/youtube/contact/yt_api_form)
   for the project. Until it passes, the workflow still uploads and the run shows
   a warning; flip each video to public by hand in YouTube Studio.
8. **Custom thumbnails** need a phone-verified channel
   (youtube.com/verify). Without it the upload still succeeds and YouTube picks
   a frame.

### 3. Review gate (recommended at first)

Create a GitHub environment named **`youtube`** (*Settings → Environments*)
and add yourself as a required reviewer. Each run then renders the video,
puts the full script in the run summary and the MP4 in the run artifacts, and
waits for your approval before uploading. Remove the reviewer when you trust it.

`YT_PRIVACY` (variable) sets the default privacy: `public` (default),
`unlisted` or `private`.

### 4. Optional music bed

Drop a track you're licensed to use on YouTube at `video/public/music/bed.mp3`
and commit it. It loops quietly under the narration, with fades. Without it,
videos are voice-only.

## Running it

- **Automatically:** weekly when the Herald publishes a release; monthly on the
  1st at 18:00 UTC.
- **By hand:** *Actions → Bard video → Run workflow*. Choose `weekly` or
  `monthly`, an episode id (`2026-W41` / `2026-10`, or blank for the latest
  report or previous month), and untick **publish** to render only (download the
  MP4 from the run's artifacts).
- An episode with a record in `video/episodes/` is skipped unless **force** is
  ticked.

## Local development

```bash
cd video
npm ci
npm run studio                       # live preview with the sample storyboard

# Full pipeline for a real episode, without YouTube:
node scripts/context.mjs --kind weekly --episode 2026-W41
#   …write out/2026-W41/storyboard.json (or copy src/sample-storyboard.json)…
node scripts/validate-storyboard.mjs out/2026-W41/storyboard.json
ELEVENLABS_API_KEY=... node scripts/tts.mjs out/2026-W41/storyboard.json   # or --dry for silent
node scripts/render.mjs 2026-W41     # → out/2026-W41/episode.mp4 + thumbnail.png
```

### Specials: the guide tour

`specials/guide-tour/` holds a one-off, roughly thirteen-minute tour of the whole
guide: an intro, one part per chapter and an outro. `BRIEF.md` is the brief the
chapter parts were written to. To remake it after the guide changes, rewrite the
parts and then:

```bash
node scripts/combine.mjs --episode guide-tour --title "The Hitchhiker's Guide to AI-Native Engineering in 13 Minutes" --out out/guide-tour/storyboard.json $(ls specials/guide-tour/*.json | sort)
ELEVENLABS_API_KEY=... node scripts/tts.mjs out/guide-tour/storyboard.json
node scripts/render.mjs guide-tour
```

### Adding a scene type

1. Add the visual's type to `src/types.ts`.
2. Implement it in `src/scenes/` (use `useClock()` for narration-synced timing).
3. Wire it into `VisualFor` in `src/Episode.tsx`.
4. Add its rules to `scripts/validate-storyboard.mjs`.
5. Document it in the scene catalog in `agents/BARD.md`.
6. Show it in `src/sample-storyboard.json`.

## Licensing notes

- **Remotion** is free for individuals and companies of up to 3 people. Larger
  companies need a [company license](https://www.remotion.dev/docs/license).
- **ElevenLabs** paid plans include commercial use of generated audio.
- Uploads set YouTube's "altered or synthetic content" flag, because the
  narration is an AI voice.
