import {loadFont as loadDisplay} from '@remotion/google-fonts/LilitaOne';
import {loadFont as loadScript} from '@remotion/google-fonts/Lobster';
import {loadFont as loadBody} from '@remotion/google-fonts/Inter';
import {loadFont as loadMono} from '@remotion/google-fonts/JetBrainsMono';
import type {Status} from './types';

// Lilita One (chunky, like the logo's "AI NATIVE ENGINEERING") and Lobster
// (the logo's "Hitchhiker's Guide" script) have one weight each; the episode
// root sets font-synthesis: none so fontWeight never fakes a bold.
const display = loadDisplay('normal', {weights: ['400'], subsets: ['latin']});
const script = loadScript('normal', {weights: ['400'], subsets: ['latin']});
const body = loadBody('normal', {weights: ['400', '500', '700'], subsets: ['latin']});
const mono = loadMono('normal', {weights: ['400', '700'], subsets: ['latin']});

export const fonts = {
  display: display.fontFamily,
  script: script.fontFamily,
  body: body.fontFamily,
  mono: mono.fontFamily,
};

// Palette taken from the logo (docs/hitchhikers-guide-to-ai-native_small.png):
// night-sky navy, sunset orange, star gold, cream, visor cyan.
export const colors = {
  bg: '#0B1030',
  bg2: '#1A2358',
  panel: '#1B2352',
  panelEdge: '#2E3A78',
  ink: '#FBF1DF',
  inkDim: '#B4B8D8',
  orange: '#F7931E',
  orangeDeep: '#C9620E',
  gold: '#FFC83D',
  outline: '#1A1210',
  coral: '#FF6B5B',
  mint: '#3DDC97',
  sky: '#38E1F0',
  violet: '#A98BFF',
  grey: '#8B8FA3',
};

export const statusColor: Record<Status, string> = {
  settled: colors.mint,
  emerging: colors.sky,
  anecdotal: colors.violet,
  stale: colors.grey,
  editorial: colors.gold,
  new: colors.coral,
  removed: '#5A5F78',
};

export const statusLabel: Record<Status, string> = {
  settled: 'Settled',
  emerging: 'Emerging',
  anecdotal: 'Anecdotal',
  stale: 'Stale',
  editorial: 'Editorial',
  new: 'New',
  removed: 'Removed',
};

/** Accent colours cycled through list items, chapters and nodes. */
export const cycle = [colors.orange, colors.sky, colors.gold, colors.mint, colors.coral];

export const FPS = 30;
export const WIDTH = 1920;
export const HEIGHT = 1080;
/** Frames each scene-to-scene transition overlaps. */
export const TRANSITION_FRAMES = 18;
/** Silence after the narration before the next transition starts. */
export const TAIL_PAD_SEC = 0.6;
