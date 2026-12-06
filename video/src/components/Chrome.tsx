import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {colors, fonts} from '../theme';

/** Top strip: show name, episode label and an episode progress bar. */
export const Chrome: React.FC<{label: string}> = ({label}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const p = Math.min(1, frame / Math.max(1, durationInFrames - 1));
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
          <span style={{color: colors.yellow}}>●</span> Hitchhiker&apos;s Guide to AI-Native Engineering
        </span>
        <span>{label}</span>
      </div>
      <div style={{position: 'absolute', top: 0, left: 0, height: 8, width: `${p * 100}%`, background: colors.yellow}} />
    </>
  );
};
