import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {colors, cycle, fonts} from '../theme';
import {countUp, ease, pop, typed} from '../components/anim';
import {useClock} from '../timing';
import type {
  BigNumberVisual,
  BulletsVisual,
  ColdOpenVisual,
  OutroVisual,
  QuoteVisual,
  TitleCardVisual,
} from '../types';
import {Emoji, Heading, Logo, Stage, TEXT_SHADOW} from './common';

export const ColdOpen: React.FC<{v: ColdOpenVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const words = v.headline.split(/\s+/);
  return (
    <Stage center>
      {v.emoji ? (
        <div style={{transform: `scale(${pop(frame, 2, 8)}) rotate(${Math.sin(frame / 10) * 8}deg)`, marginBottom: 30}}>
          <Emoji size={150}>{v.emoji}</Emoji>
        </div>
      ) : null}
      <div style={{fontFamily: fonts.display, fontSize: 112, textAlign: 'center', lineHeight: 1.08, textShadow: TEXT_SHADOW}}>
        {words.map((w, i) => {
          const p = pop(frame, 8 + i * 4, 9);
          return (
            <span
              key={i}
              style={{
                display: 'inline-block',
                marginRight: 26,
                transform: `translateY(${(1 - p) * 60}px) scale(${0.6 + 0.4 * p})`,
                opacity: Math.min(1, p * 1.4),
                color: i === words.length - 1 ? colors.orange : colors.ink,
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
      {v.subline ? (
        <div style={{marginTop: 34, fontSize: 44, color: colors.inkDim, opacity: ease(frame, 14 + words.length * 4)}}>
          {v.subline}
        </div>
      ) : null}
    </Stage>
  );
};

export const TitleCard: React.FC<{v: TitleCardVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const badge = pop(frame, 2, 9);
  const title = pop(frame, 10);
  return (
    <Stage center>
      {v.logo ? (
        <div style={{marginTop: -40, marginBottom: 10}}>
          <Logo size={420} at={2} />
        </div>
      ) : null}
      {/* Kicker: cream script on an orange banner, like the logo's lettering. */}
      <div
        style={{
          transform: `scale(${badge}) rotate(${(1 - badge) * -20 - 2}deg)`,
          background: colors.orange,
          border: `4px solid ${colors.outline}`,
          color: colors.ink,
          fontFamily: fonts.script,
          fontSize: 58,
          padding: '4px 40px 10px',
          borderRadius: 22,
          marginBottom: 32,
          textShadow: `0 3px 0 ${colors.outline}`,
          boxShadow: `0 6px 0 ${colors.outline}`,
        }}
      >
        {v.kicker}
      </div>
      <div
        style={{
          fontFamily: fonts.display,
          fontSize: v.logo ? 96 : 128,
          textShadow: `0 7px 0 ${colors.outline}`,
          textAlign: 'center',
          lineHeight: 1.02,
          transform: `translateY(${(1 - title) * 80}px)`,
          opacity: Math.min(1, title * 1.5),
        }}
      >
        {v.title}
      </div>
      {v.subtitle ? (
        <div style={{marginTop: 30, fontSize: 46, color: colors.inkDim, opacity: ease(frame, 22)}}>{v.subtitle}</div>
      ) : null}
    </Stage>
  );
};

export const Bullets: React.FC<{v: BulletsVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const n = v.items.length;
  const size = n > 4 ? 44 : 52;
  return (
    <Stage>
      <Heading>{v.heading}</Heading>
      <div style={{display: 'flex', flexDirection: 'column', gap: n > 4 ? 22 : 32}}>
        {v.items.map((item, i) => {
          const at = clock.revealAt(i, n, item.cue);
          const p = pop(frame, at);
          const accent = cycle[i % cycle.length];
          return (
            <div
              key={i}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 26,
                transform: `translateX(${(1 - p) * 120}px)`,
                opacity: Math.min(1, p * 1.6),
                background: colors.panel,
                borderLeft: `10px solid ${accent}`,
                borderRadius: 18,
                padding: '18px 30px',
                maxWidth: 1560,
              }}
            >
              <Emoji size={size + 6}>{item.icon ?? '✦'}</Emoji>
              <span style={{fontSize: size, fontWeight: 500, lineHeight: 1.22}}>{item.text}</span>
            </div>
          );
        })}
      </div>
    </Stage>
  );
};

export const BigNumber: React.FC<{v: BigNumberVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const at = clock.audioStart;
  const p = pop(frame, at, 8);
  const shake = frame - at > 36 && frame - at < 46 ? Math.sin(frame * 2.2) * 6 : 0;
  return (
    <Stage center>
      <div
        style={{
          fontFamily: fonts.display,
          fontWeight: 700,
          fontSize: 300,
          lineHeight: 1,
          color: colors.orange,
          transform: `scale(${0.4 + 0.6 * p}) translateX(${shake}px)`,
          textShadow: `0 0 60px rgba(255,210,63,0.35)`,
        }}
      >
        {v.prefix ?? ''}
        {countUp(v.value, frame, at)}
        {v.suffix ?? ''}
      </div>
      <div style={{fontSize: 64, fontWeight: 700, marginTop: 20, opacity: ease(frame, at + 20), textAlign: 'center'}}>
        {v.label}
      </div>
      {v.sublabel ? (
        <div style={{fontSize: 40, color: colors.inkDim, marginTop: 16, opacity: ease(frame, at + 34), textAlign: 'center'}}>
          {v.sublabel}
        </div>
      ) : null}
    </Stage>
  );
};

export const Quote: React.FC<{v: QuoteVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  // Type the quote out over ~60% of the narration so it lands with the voice.
  const cps = Math.max(30, v.text.length / ((clock.audioFrames * 0.6) / 30));
  const shown = typed(v.text, frame, clock.audioStart, cps);
  const cursor = shown.length < v.text.length && Math.floor(frame / 8) % 2 === 0;
  return (
    <Stage center>
      <div style={{position: 'relative', maxWidth: 1480}}>
        <div
          style={{
            position: 'absolute',
            left: -130,
            top: -150,
            fontFamily: fonts.display,
            fontSize: 300,
            color: colors.orange,
            opacity: 0.5 * pop(frame, 2),
          }}
        >
          “
        </div>
        <div style={{fontFamily: fonts.display, fontWeight: 600, fontSize: 66, lineHeight: 1.25}}>
          {shown}
          <span style={{opacity: cursor ? 1 : 0, color: colors.orange}}>▌</span>
        </div>
        <div
          style={{
            marginTop: 40,
            fontSize: 38,
            color: colors.inkDim,
            opacity: interpolate(shown.length / v.text.length, [0.85, 1], [0, 1], {extrapolateLeft: 'clamp'}),
          }}
        >
          — {v.attribution}
        </div>
      </div>
    </Stage>
  );
};

export const Outro: React.FC<{v: OutroVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const items = v.items ?? [];
  return (
    <Stage center>
      <div style={{marginTop: -60, marginBottom: 6}}>
        <Logo size={300} at={0} />
      </div>
      <div
        style={{
          fontFamily: fonts.display,
          fontSize: 110,
          textAlign: 'center',
          textShadow: `0 6px 0 ${colors.outline}`,
          transform: `scale(${pop(frame, 4, 9)})`,
          color: colors.orange,
        }}
      >
        {v.headline}
      </div>
      <div style={{display: 'flex', gap: 24, marginTop: 44, flexWrap: 'wrap', justifyContent: 'center', maxWidth: 1500}}>
        {items.map((it, i) => {
          const p = pop(frame, clock.revealAt(i, items.length));
          return (
            <div
              key={i}
              style={{
                fontSize: 38,
                fontWeight: 700,
                padding: '12px 28px',
                borderRadius: 999,
                background: cycle[i % cycle.length],
                color: colors.bg,
                transform: `scale(${p})`,
              }}
            >
              {it}
            </div>
          );
        })}
      </div>
      {v.signoff ? (
        <div style={{marginTop: 50, fontSize: 44, color: colors.inkDim, opacity: ease(frame, clock.audioStart + clock.audioFrames * 0.6)}}>
          {v.signoff}
        </div>
      ) : null}
    </Stage>
  );
};
