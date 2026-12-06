import React, {useMemo} from 'react';
import {AbsoluteFill, random, useCurrentFrame} from 'remotion';
import {colors, HEIGHT, WIDTH} from '../theme';

const STARS = 140;

/** Deep-space backdrop: slow parallax starfield plus two drifting glows. */
export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const stars = useMemo(
    () =>
      new Array(STARS).fill(0).map((_, i) => ({
        x: random(`x${i}`) * WIDTH,
        y: random(`y${i}`) * HEIGHT,
        r: 0.6 + random(`r${i}`) * 2.2,
        speed: 0.05 + random(`s${i}`) * 0.35,
        phase: random(`p${i}`) * Math.PI * 2,
      })),
    [],
  );
  const drift = frame * 0.6;

  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 30% 20%, ${colors.bg2} 0%, ${colors.bg} 70%)`}}>
      <div
        style={{
          position: 'absolute',
          width: 900,
          height: 900,
          borderRadius: '50%',
          left: 1250 + Math.sin(frame / 140) * 60,
          top: -300 + Math.cos(frame / 170) * 40,
          background: 'radial-gradient(circle, rgba(179,136,255,0.18) 0%, rgba(179,136,255,0) 65%)',
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: 1000,
          height: 1000,
          borderRadius: '50%',
          left: -350 + Math.cos(frame / 160) * 50,
          top: 450 + Math.sin(frame / 120) * 40,
          background: 'radial-gradient(circle, rgba(76,201,240,0.14) 0%, rgba(76,201,240,0) 65%)',
        }}
      />
      <svg width={WIDTH} height={HEIGHT} style={{position: 'absolute'}}>
        {stars.map((s, i) => {
          const x = (s.x - drift * s.speed + WIDTH * 4) % WIDTH;
          const twinkle = 0.45 + 0.55 * Math.abs(Math.sin(frame / 25 + s.phase));
          return <circle key={i} cx={x} cy={s.y} r={s.r} fill={colors.ink} opacity={twinkle * 0.8} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};
