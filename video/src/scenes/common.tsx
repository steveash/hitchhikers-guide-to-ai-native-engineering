import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {colors, fonts} from '../theme';
import {pop} from '../components/anim';

/** Hard drop shadow in the logo's outline colour, for display type. */
export const TEXT_SHADOW = `0 5px 0 ${colors.outline}`;

/** The guide's logo (public/logo.png), springing in. */
export const Logo: React.FC<{size: number; at?: number}> = ({size, at = 0}) => {
  const frame = useCurrentFrame();
  const p = pop(frame, at, 9);
  return (
    <Img
      src={staticFile('logo.png')}
      style={{
        width: size,
        height: size,
        transform: `scale(${p}) rotate(${(1 - p) * -12 + Math.sin(frame / 30) * 2}deg)`,
        filter: 'drop-shadow(0 14px 28px rgba(0,0,0,0.5))',
      }}
    />
  );
};

/** Content area that keeps clear of the top strip, captions and mascot. */
export const Stage: React.FC<{children: React.ReactNode; center?: boolean}> = ({children, center}) => (
  <AbsoluteFill
    style={{
      padding: '120px 120px 210px 120px',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: center ? 'center' : 'flex-start',
      alignItems: center ? 'center' : 'stretch',
      color: colors.ink,
      fontFamily: fonts.body,
    }}
  >
    {children}
  </AbsoluteFill>
);

/** Scene heading that springs in from the left with an underline swipe. */
export const Heading: React.FC<{children: React.ReactNode; at?: number; color?: string}> = ({
  children,
  at = 4,
  color = colors.orange,
}) => {
  const frame = useCurrentFrame();
  const p = pop(frame, at);
  return (
    <div style={{marginBottom: 44, transform: `translateX(${(1 - p) * -80}px)`, opacity: Math.min(1, p * 1.5)}}>
      <div style={{fontFamily: fonts.display, fontSize: 80, lineHeight: 1.05, letterSpacing: 0.5, textShadow: TEXT_SHADOW}}>
        {children}
      </div>
      <div style={{height: 8, width: 220 * p, background: color, borderRadius: 4, marginTop: 14}} />
    </div>
  );
};

/** Emoji rendered at a consistent size and baseline. */
export const Emoji: React.FC<{children: string; size?: number}> = ({children, size = 64}) => (
  <span style={{fontSize: size, lineHeight: 1, display: 'inline-block', width: size * 1.2, textAlign: 'center'}}>
    {children}
  </span>
);
