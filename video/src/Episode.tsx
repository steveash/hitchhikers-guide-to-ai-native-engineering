import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useVideoConfig} from 'remotion';
import {TransitionSeries, linearTiming} from '@remotion/transitions';
import {slide} from '@remotion/transitions/slide';
import {wipe} from '@remotion/transitions/wipe';
import {clockWipe} from '@remotion/transitions/clock-wipe';
import {flip} from '@remotion/transitions/flip';
import {Background} from './components/Background';
import {Captions} from './components/Captions';
import {Chrome} from './components/Chrome';
import {Mascot} from './components/Mascot';
import {BeforeAfter, ChapterMap, ClaimShift, FlowDiagram} from './scenes/DataScenes';
import {BigNumber, Bullets, ColdOpen, Outro, Quote, TitleCard} from './scenes/TextScenes';
import {HEIGHT, TRANSITION_FRAMES, WIDTH} from './theme';
import {ClockProvider, makeClock, sceneFrames} from './timing';
import type {RenderProps, Visual} from './types';

const VisualFor: React.FC<{v: Visual}> = ({v}) => {
  switch (v.type) {
    case 'cold_open':
      return <ColdOpen v={v} />;
    case 'title_card':
      return <TitleCard v={v} />;
    case 'chapter_map':
      return <ChapterMap v={v} />;
    case 'claim_shift':
      return <ClaimShift v={v} />;
    case 'before_after':
      return <BeforeAfter v={v} />;
    case 'bullets':
      return <Bullets v={v} />;
    case 'big_number':
      return <BigNumber v={v} />;
    case 'flow_diagram':
      return <FlowDiagram v={v} />;
    case 'quote':
      return <Quote v={v} />;
    case 'outro':
      return <Outro v={v} />;
  }
};

// Rotate through a few lively, GPU-free transitions so scene changes vary.
const transitionFor = (i: number) => {
  const presentations = [
    slide({direction: 'from-right'}),
    wipe({direction: 'from-left'}),
    flip({direction: 'from-right'}),
    slide({direction: 'from-bottom'}),
    clockWipe({width: WIDTH, height: HEIGHT}),
  ];
  return presentations[i % presentations.length];
};

export const episodeLabel = (episode: string, kind: 'weekly' | 'monthly' | 'overview', label?: string): string => {
  if (label) return label;
  if (kind === 'overview') return 'The guide in ten minutes';
  if (kind === 'weekly') {
    const m = episode.match(/^(\d{4})-W(\d{2})$/);
    return m ? `Week ${Number(m[2])} · ${m[1]}` : episode;
  }
  const d = new Date(`${episode}-01T00:00:00Z`);
  return isNaN(d.getTime())
    ? episode
    : `${d.toLocaleString('en-US', {month: 'long', timeZone: 'UTC'})} ${d.getUTCFullYear()} roll-up`;
};

export const Episode: React.FC<RenderProps> = ({storyboard, timings, music}) => {
  const {durationInFrames} = useVideoConfig();
  const label = episodeLabel(storyboard.episode, storyboard.kind, storyboard.label);
  // Where each scene starts in the episode, for per-scene top-bar labels and
  // the chapter tick marks on the progress bar.
  const sections: {start: number; label: string}[] = [];
  let at = 0;
  storyboard.scenes.forEach((s, i) => {
    const lbl = s.section ?? label;
    if (!sections.length || sections[sections.length - 1].label !== lbl) sections.push({start: at, label: lbl});
    at += sceneFrames(timings[i]) - TRANSITION_FRAMES;
  });
  return (
    <AbsoluteFill style={{fontSynthesis: 'none'}}>
      <Background />
      <TransitionSeries>
        {storyboard.scenes.map((scene, i) => {
          const t = timings[i];
          const clock = makeClock(t);
          return (
            <React.Fragment key={scene.id}>
              {i > 0 ? (
                <TransitionSeries.Transition
                  presentation={transitionFor(i) as never}
                  timing={linearTiming({durationInFrames: TRANSITION_FRAMES})}
                />
              ) : null}
              <TransitionSeries.Sequence durationInFrames={sceneFrames(t)}>
                <ClockProvider clock={clock}>
                  <AbsoluteFill>
                    <VisualFor v={scene.visual} />
                    {t.audio ? (
                      <Sequence from={clock.audioStart}>
                        <Audio src={staticFile(t.audio)} />
                      </Sequence>
                    ) : null}
                    <Captions />
                    <Mascot audio={t.audio} audioStart={clock.audioStart} />
                  </AbsoluteFill>
                </ClockProvider>
              </TransitionSeries.Sequence>
            </React.Fragment>
          );
        })}
      </TransitionSeries>
      {music ? (
        <Audio
          src={staticFile(music)}
          loop
          volume={(f) => {
            // Fade in over 1s, sit low under the voice, fade out over the last 2s.
            const fadeIn = Math.min(1, f / 30);
            const fadeOut = Math.min(1, (durationInFrames - f) / 60);
            return 0.09 * Math.max(0, Math.min(fadeIn, fadeOut));
          }}
        />
      ) : null}
      <Chrome sections={sections} />
    </AbsoluteFill>
  );
};
