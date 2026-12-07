// Shared types for the Bard storyboard (written by Claude) and the render
// props (storyboard + per-scene audio timing, written by scripts/tts.mjs).
//
// The storyboard schema is documented for the agent in agents/BARD.md and
// enforced by scripts/validate-storyboard.mjs. Keep all three in step.

export type Status = 'settled' | 'emerging' | 'anecdotal' | 'stale' | 'editorial' | 'new' | 'removed';

export type ColdOpenVisual = {type: 'cold_open'; headline: string; subline?: string; emoji?: string};
export type TitleCardVisual = {
  type: 'title_card';
  kicker: string;
  title: string;
  subtitle?: string;
  /** Show the guide's logo above the kicker. */
  logo?: boolean;
};
export type ChapterMapVisual = {
  type: 'chapter_map';
  caption?: string;
  /** `badge` replaces the number shown on the planet (planet size still follows `changes`). */
  chapters: {title: string; changes: number; highlight?: boolean; note?: string; badge?: string}[];
};
export type ClaimShiftVisual = {
  type: 'claim_shift';
  caption?: string;
  shifts: {from: Status; to: Status; count: number; label?: string; cue?: string}[];
};
export type BeforeAfterVisual = {
  type: 'before_after';
  chapter: string;
  label?: string;
  before: string;
  after: string;
  /** Panel tags; default BEFORE / AFTER. E.g. "Instead of" / "Do this". */
  beforeTag?: string;
  afterTag?: string;
};
export type BulletsVisual = {
  type: 'bullets';
  heading: string;
  items: {text: string; icon?: string; cue?: string}[];
};
export type BigNumberVisual = {
  type: 'big_number';
  value: number;
  prefix?: string;
  suffix?: string;
  label: string;
  sublabel?: string;
};
export type FlowDiagramVisual = {
  type: 'flow_diagram';
  title?: string;
  nodes: {id: string; label: string; icon?: string; cue?: string}[];
  edges: {from: string; to: string; label?: string}[];
};
export type QuoteVisual = {type: 'quote'; text: string; attribution: string};
export type OutroVisual = {type: 'outro'; headline: string; items?: string[]; signoff?: string};

export type Visual =
  | ColdOpenVisual
  | TitleCardVisual
  | ChapterMapVisual
  | ClaimShiftVisual
  | BeforeAfterVisual
  | BulletsVisual
  | BigNumberVisual
  | FlowDiagramVisual
  | QuoteVisual
  | OutroVisual;

export type Scene = {
  id: string;
  /** Spoken text. May contain ElevenLabs v3 audio tags like [laughs]. */
  narration: string;
  visual: Visual;
  /** Top-bar label while this scene plays (set by combine.mjs for multi-part episodes). */
  section?: string;
};

export type Storyboard = {
  episode: string; // 2026-W41 or 2026-10
  kind: 'weekly' | 'monthly' | 'overview';
  /** Top-bar label for overview episodes (weekly/monthly derive theirs). */
  label?: string;
  title: string; // YouTube title
  description: string; // YouTube description
  tags?: string[];
  thumbnail: {kicker: string; headline: string; emoji?: string};
  scenes: Scene[];
};

export type WordTiming = {word: string; start: number; end: number};

export type SceneTiming = {
  id: string;
  /** Path relative to the Remotion public dir, or null for a silent dry run. */
  audio: string | null;
  durationSec: number;
  /** Spoken words with timings (seconds, scene-relative). Empty if unknown. */
  words: WordTiming[];
};

export type RenderProps = {
  storyboard: Storyboard;
  timings: SceneTiming[];
  /** Optional looping music bed, relative to the public dir. */
  music: string | null;
};
