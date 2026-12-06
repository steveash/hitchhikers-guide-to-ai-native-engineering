import React, {useMemo} from 'react';
import {useCurrentFrame} from 'remotion';
import {colors, FPS, fonts} from '../theme';
import {useClock} from '../timing';
import type {WordTiming} from '../types';

const MAX_WORDS = 8;

/** Split word timings into short caption lines, breaking after punctuation. */
const chunk = (words: WordTiming[]): WordTiming[][] => {
  const out: WordTiming[][] = [];
  let cur: WordTiming[] = [];
  for (const w of words) {
    cur.push(w);
    if (cur.length >= MAX_WORDS || /[.!?;:—]$/.test(w.word) || (cur.length >= 5 && /,$/.test(w.word))) {
      out.push(cur);
      cur = [];
    }
  }
  if (cur.length) out.push(cur);
  return out;
};

/** Word-highlighted captions for the current scene's narration. */
export const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const lines = useMemo(() => chunk(clock.words), [clock.words]);
  if (lines.length === 0) return null;

  const t = (frame - clock.audioStart) / FPS;
  if (t < 0) return null;
  const line = lines.find((l, i) => t < (lines[i + 1]?.[0].start ?? Infinity)) ?? lines[lines.length - 1];
  if (t > line[line.length - 1].end + 0.8) return null;

  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        bottom: 54,
        display: 'flex',
        justifyContent: 'center',
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          maxWidth: 1300,
          background: 'rgba(11,16,38,0.78)',
          border: `2px solid ${colors.panelEdge}`,
          borderRadius: 18,
          padding: '12px 26px',
          fontFamily: fonts.body,
          fontWeight: 700,
          fontSize: 36,
          lineHeight: 1.3,
          color: colors.ink,
          textAlign: 'center',
        }}
      >
        {line.map((w, i) => {
          const active = t >= w.start && t < w.end + 0.05;
          const spoken = t >= w.start;
          return (
            <span key={i} style={{color: active ? colors.orange : spoken ? colors.ink : colors.inkDim}}>
              {w.word}
              {i < line.length - 1 ? ' ' : ''}
            </span>
          );
        })}
      </div>
    </div>
  );
};
