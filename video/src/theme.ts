import {loadFont as loadDisplay} from '@remotion/google-fonts/Fredoka';
import {loadFont as loadBody} from '@remotion/google-fonts/Inter';
import {loadFont as loadMono} from '@remotion/google-fonts/JetBrainsMono';
import type {Status} from './types';

const display = loadDisplay('normal', {weights: ['500', '600', '700'], subsets: ['latin']});
const body = loadBody('normal', {weights: ['400', '500', '700'], subsets: ['latin']});
const mono = loadMono('normal', {weights: ['400', '700'], subsets: ['latin']});

export const fonts = {
  display: display.fontFamily,
  body: body.fontFamily,
  mono: mono.fontFamily,
};

export const colors = {
  bg: '#0B1026',
  bg2: '#141B3D',
  panel: '#1C2550',
  panelEdge: '#2B3770',
  ink: '#F5F3EA',
  inkDim: '#A9B0D6',
  yellow: '#FFD23F',
  coral: '#FF6B6B',
  mint: '#3DDC97',
  sky: '#4CC9F0',
  violet: '#B388FF',
  grey: '#8B8FA3',
};

export const statusColor: Record<Status, string> = {
  settled: colors.mint,
  emerging: colors.sky,
  anecdotal: colors.violet,
  stale: colors.grey,
  editorial: colors.yellow,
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
export const cycle = [colors.yellow, colors.sky, colors.mint, colors.coral, colors.violet];

export const FPS = 30;
export const WIDTH = 1920;
export const HEIGHT = 1080;
/** Frames each scene-to-scene transition overlaps. */
export const TRANSITION_FRAMES = 18;
/** Silence after the narration before the next transition starts. */
export const TAIL_PAD_SEC = 0.6;
