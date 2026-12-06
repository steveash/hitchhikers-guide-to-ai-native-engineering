import React from 'react';
import {Composition, Still} from 'remotion';
import {Episode} from './Episode';
import {Thumbnail} from './Thumbnail';
import {sampleProps} from './sample';
import {FPS, HEIGHT, WIDTH} from './theme';
import {episodeFrames} from './timing';
import type {RenderProps} from './types';

export const Root: React.FC = () => (
  <>
    <Composition
      id="Episode"
      component={Episode as React.FC<Record<string, unknown>>}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
      durationInFrames={300}
      defaultProps={sampleProps as unknown as Record<string, unknown>}
      calculateMetadata={({props}) => ({
        durationInFrames: episodeFrames((props as unknown as RenderProps).timings),
      })}
    />
    <Still
      id="Thumbnail"
      component={Thumbnail as React.FC<Record<string, unknown>>}
      width={1280}
      height={720}
      defaultProps={sampleProps as unknown as Record<string, unknown>}
    />
  </>
);
