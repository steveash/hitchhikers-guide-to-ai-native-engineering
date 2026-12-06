import React, {useMemo} from 'react';
import {AbsoluteFill, random, useCurrentFrame} from 'remotion';
import {colors, HEIGHT, WIDTH} from '../theme';

const STARS = 140;

/**
 * Night-sky backdrop after the logo: parallax starfield, two drifting glows
 * and an orange orbit swoosh with a gold star travelling along it.
 */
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
          background: 'radial-gradient(circle, rgba(247,147,30,0.13) 0%, rgba(247,147,30,0) 65%)',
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
        <Orbit frame={frame} />
      </svg>
    </AbsoluteFill>
  );
};

/** A wide tilted ellipse, like the logo's ring, with a twinkling gold star riding it. */
const Orbit: React.FC<{frame: number}> = ({frame}) => {
  const cx = WIDTH * 0.5;
  const cy = HEIGHT * 0.5;
  const rx = 1150;
  const ry = 300;
  const tilt = -14;
  const a = frame / 260;
  const sx = Math.cos(a) * rx;
  const sy = Math.sin(a) * ry;
  const rad = (tilt * Math.PI) / 180;
  const x = cx + sx * Math.cos(rad) - sy * Math.sin(rad);
  const y = cy + sx * Math.sin(rad) + sy * Math.cos(rad);
  const tw = 0.8 + 0.2 * Math.sin(frame / 6);
  return (
    <g>
      <ellipse
        cx={cx}
        cy={cy}
        rx={rx}
        ry={ry}
        transform={`rotate(${tilt} ${cx} ${cy})`}
        fill="none"
        stroke={colors.orange}
        strokeWidth={5}
        strokeDasharray="1400 900"
        strokeDashoffset={-frame * 3}
        opacity={0.22}
      />
      <g transform={`translate(${x} ${y}) scale(${tw})`} opacity={0.85}>
        <circle r={22} fill={colors.gold} opacity={0.18} />
        <path d="M 0 -20 Q 3 -3 20 0 Q 3 3 0 20 Q -3 3 -20 0 Q -3 -3 0 -20 Z" fill={colors.gold} />
      </g>
    </g>
  );
};
