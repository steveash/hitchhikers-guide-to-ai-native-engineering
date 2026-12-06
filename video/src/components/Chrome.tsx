import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {colors, fonts} from '../theme';

type Section = {start: number; label: string};

/**
 * Top strip: show name, the current section's label and an episode progress
 * bar. With more than one section the bar gets a tick at each section start.
 */
export const Chrome: React.FC<{sections: Section[]}> = ({sections}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const p = Math.min(1, frame / Math.max(1, durationInFrames - 1));
  const current = [...sections].reverse().find((s) => frame >= s.start) ?? sections[0];
  return (
    <>
      <div
        style={{
          position: 'absolute',
          top: 34,
          left: 64,
          right: 64,
          display: 'flex',
          justifyContent: 'space-between',
          fontFamily: fonts.display,
          fontWeight: 600,
          fontSize: 26,
          letterSpacing: 1,
          color: colors.inkDim,
          textTransform: 'uppercase',
        }}
      >
        <span>
          <span style={{color: colors.orange}}>●</span> Hitchhiker&apos;s Guide to AI-Native Engineering
        </span>
        <span>{current?.label ?? ''}</span>
      </div>
      <div style={{position: 'absolute', top: 0, left: 0, height: 8, width: `${p * 100}%`, background: colors.orange}} />
      {sections.length > 1
        ? sections.slice(1).map((s, i) => (
            <div
              key={i}
              style={{
                position: 'absolute',
                top: 0,
                left: `${(s.start / durationInFrames) * 100}%`,
                width: 4,
                height: 14,
                background: frame >= s.start ? colors.bg : colors.panelEdge,
              }}
            />
          ))
        : null}
    </>
  );
};
