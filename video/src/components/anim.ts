import {interpolate, spring} from 'remotion';
import {FPS} from '../theme';

/** 0→1 springy entrance starting at frame `at`. Overshoots a little: fun. */
export const pop = (frame: number, at: number, damping = 11): number =>
  spring({frame: frame - at, fps: FPS, config: {damping, mass: 0.6, stiffness: 140}});

/** 0→1 gentle entrance starting at `at`, no overshoot. */
export const ease = (frame: number, at: number, dur = 14): number =>
  interpolate(frame, [at, at + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

/** Characters of `text` visible for a typewriter that starts at `at`. */
export const typed = (text: string, frame: number, at: number, cps = 38): string => {
  const n = Math.max(0, Math.floor(((frame - at) / FPS) * cps));
  return text.slice(0, n);
};

/** Count up from 0 to `value`, starting at `at` over `dur` frames. */
export const countUp = (value: number, frame: number, at: number, dur = 36): number => {
  const p = interpolate(frame, [at, at + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const eased = 1 - Math.pow(1 - p, 3);
  // Keep the value's own precision: 23.8 counts up as 0.0 … 23.8, not 24.
  const decimals = (String(value).split('.')[1] ?? '').length;
  const f = 10 ** decimals;
  return Math.round(value * eased * f) / f;
};
