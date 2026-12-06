import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {Background} from './components/Background';
import {Mascot} from './components/Mascot';
import {episodeLabel} from './Episode';
import {colors, fonts} from './theme';
import type {RenderProps} from './types';

/** 1280x720 YouTube thumbnail: big headline, kicker badge, mascot. */
export const Thumbnail: React.FC<RenderProps> = ({storyboard}) => {
  const {thumbnail, episode, kind} = storyboard;
  return (
    <AbsoluteFill style={{fontFamily: fonts.display, color: colors.ink, fontSynthesis: 'none'}}>
      <Background />
      <AbsoluteFill style={{padding: '70px 80px', display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
        <div
          style={{
            alignSelf: 'flex-start',
            background: colors.orange,
            border: `4px solid ${colors.outline}`,
            color: colors.ink,
            fontFamily: fonts.script,
            fontSize: 46,
            padding: '2px 30px 8px',
            borderRadius: 18,
            textShadow: `0 3px 0 ${colors.outline}`,
            boxShadow: `0 5px 0 ${colors.outline}`,
            marginBottom: 28,
          }}
        >
          {thumbnail.kicker}
        </div>
        <div style={{fontWeight: 700, fontSize: 96, lineHeight: 1.02, maxWidth: 760, textShadow: `0 7px 0 ${colors.outline}`}}>
          {thumbnail.emoji ? <span style={{marginRight: 20}}>{thumbnail.emoji}</span> : null}
          {thumbnail.headline}
        </div>
        <div style={{marginTop: 30, fontSize: 38, color: colors.orange, fontWeight: 600}}>{episodeLabel(episode, kind, storyboard.label)}</div>
      </AbsoluteFill>
      <Img
        src={staticFile('logo.png')}
        style={{position: 'absolute', right: 40, top: 30, width: 250, height: 250, filter: 'drop-shadow(0 10px 20px rgba(0,0,0,0.5))'}}
      />
      <div style={{position: 'absolute', right: 30, bottom: 30, transform: 'scale(1.5)', transformOrigin: 'bottom right'}}>
        <div style={{position: 'relative', width: 312, height: 330}}>
          <Mascot audio={null} audioStart={0} />
        </div>
      </div>
    </AbsoluteFill>
  );
};
