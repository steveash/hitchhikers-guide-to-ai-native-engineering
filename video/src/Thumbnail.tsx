import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Background} from './components/Background';
import {Mascot} from './components/Mascot';
import {episodeLabel} from './Episode';
import {colors, fonts} from './theme';
import type {RenderProps} from './types';

/** 1280x720 YouTube thumbnail: big headline, kicker badge, mascot. */
export const Thumbnail: React.FC<RenderProps> = ({storyboard}) => {
  const {thumbnail, episode, kind} = storyboard;
  return (
    <AbsoluteFill style={{fontFamily: fonts.display, color: colors.ink}}>
      <Background />
      <AbsoluteFill style={{padding: '70px 80px', display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
        <div
          style={{
            alignSelf: 'flex-start',
            background: colors.coral,
            color: colors.bg,
            fontWeight: 700,
            fontSize: 40,
            padding: '8px 28px',
            borderRadius: 999,
            textTransform: 'uppercase',
            letterSpacing: 2,
            marginBottom: 28,
          }}
        >
          {thumbnail.kicker}
        </div>
        <div style={{fontWeight: 700, fontSize: 104, lineHeight: 1.0, maxWidth: 900, textShadow: '0 6px 0 rgba(0,0,0,0.35)'}}>
          {thumbnail.emoji ? <span style={{marginRight: 20}}>{thumbnail.emoji}</span> : null}
          {thumbnail.headline}
        </div>
        <div style={{marginTop: 30, fontSize: 38, color: colors.yellow, fontWeight: 600}}>{episodeLabel(episode, kind, storyboard.label)}</div>
      </AbsoluteFill>
      <div style={{position: 'absolute', right: 30, bottom: 60, transform: 'scale(1.5)', transformOrigin: 'bottom right'}}>
        <div style={{position: 'relative', width: 312, height: 330}}>
          <Mascot audio={null} audioStart={0} />
        </div>
      </div>
    </AbsoluteFill>
  );
};
