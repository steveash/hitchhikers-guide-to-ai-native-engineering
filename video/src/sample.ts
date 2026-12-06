import storyboard from './sample-storyboard.json';
import {stripTags} from './timing';
import type {RenderProps, Storyboard} from './types';

// Silent preview props for Remotion Studio: durations estimated at a relaxed
// 2.6 spoken words per second, no audio, no word timings (captions off).
const sb = storyboard as Storyboard;
export const sampleProps: RenderProps = {
  storyboard: sb,
  timings: sb.scenes.map((s) => ({
    id: s.id,
    audio: null,
    durationSec: Math.max(2.5, stripTags(s.narration).split(/\s+/).length / 2.6),
    words: [],
  })),
  music: null,
};
