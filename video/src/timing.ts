import React, {createContext, useContext} from 'react';
import {FPS, TAIL_PAD_SEC, TRANSITION_FRAMES} from './theme';
import type {SceneTiming, WordTiming} from './types';

/** Frames a scene occupies, including its transition lead-in and tail pad. */
export const sceneFrames = (t: SceneTiming): number =>
  TRANSITION_FRAMES + Math.ceil((t.durationSec + TAIL_PAD_SEC) * FPS);

/** Total frames of an episode once transitions overlap neighbouring scenes. */
export const episodeFrames = (timings: SceneTiming[]): number => {
  const sum = timings.reduce((acc, t) => acc + sceneFrames(t), 0);
  return Math.max(1, sum - TRANSITION_FRAMES * Math.max(0, timings.length - 1));
};

const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, '');

/** Index of the first spoken word where `cue` (one or more words) begins. */
export const findCue = (words: WordTiming[], cue: string): number => {
  const parts = cue.split(/\s+/).map(norm).filter(Boolean);
  if (parts.length === 0) return -1;
  for (let i = 0; i + parts.length <= words.length; i++) {
    let ok = true;
    for (let j = 0; j < parts.length; j++) {
      const w = norm(words[i + j].word);
      // startsWith tolerates plurals/possessives: cue "agent" matches "agents".
      if (!(w === parts[j] || (parts[j].length >= 3 && w.startsWith(parts[j])))) {
        ok = false;
        break;
      }
    }
    if (ok) return i;
  }
  return -1;
};

export type SceneClock = {
  /** Frame (scene-relative) where narration audio begins. */
  audioStart: number;
  /** Narration length in frames. */
  audioFrames: number;
  durationInFrames: number;
  words: WordTiming[];
  /**
   * Frame at which item `index` of `count` should appear: the moment its cue
   * word is spoken if we have word timings and the cue is found, otherwise an
   * even spread across the first ~80% of the narration.
   */
  revealAt: (index: number, count: number, cue?: string) => number;
};

export const makeClock = (t: SceneTiming): SceneClock => {
  const audioStart = TRANSITION_FRAMES;
  const audioFrames = Math.max(1, Math.round(t.durationSec * FPS));
  return {
    audioStart,
    audioFrames,
    durationInFrames: sceneFrames(t),
    words: t.words,
    revealAt: (index, count, cue) => {
      if (cue && t.words.length > 0) {
        const i = findCue(t.words, cue);
        if (i >= 0) return audioStart + Math.max(0, Math.round(t.words[i].start * FPS) - 6);
      }
      const span = audioFrames * 0.8;
      const lead = Math.min(12, audioFrames * 0.1);
      return Math.round(audioStart + lead + (index / Math.max(1, count)) * span);
    },
  };
};

export const ClockContext = createContext<SceneClock | null>(null);

export const useClock = (): SceneClock => {
  const c = useContext(ClockContext);
  if (!c) throw new Error('useClock must be used inside a scene');
  return c;
};

export const ClockProvider: React.FC<{clock: SceneClock; children: React.ReactNode}> = ({clock, children}) =>
  React.createElement(ClockContext.Provider, {value: clock}, children);

/** Strip ElevenLabs audio tags ("[laughs]") from text meant for the screen. */
export const stripTags = (s: string): string => s.replace(/\[[^\]]*\]/g, '').replace(/\s{2,}/g, ' ').trim();
