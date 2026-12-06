import React, {useMemo} from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {colors, cycle, fonts, statusColor, statusLabel} from '../theme';
import {ease, pop, typed} from '../components/anim';
import {useClock} from '../timing';
import type {BeforeAfterVisual, ChapterMapVisual, ClaimShiftVisual, FlowDiagramVisual, Status} from '../types';
import {Emoji, Heading, Stage} from './common';

// ---------------------------------------------------------------- chapter map

/** Chapters as planets along a dotted route; changed ones grow and glow. */
export const ChapterMap: React.FC<{v: ChapterMapVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const n = v.chapters.length;
  const max = Math.max(1, ...v.chapters.map((c) => c.changes));
  const left = 210;
  const right = 1710;
  const pts = v.chapters.map((_, i) => ({
    x: n === 1 ? 960 : left + (i * (right - left)) / (n - 1),
    y: 470 + Math.sin(i * 1.3) * 110,
  }));
  const routeP = ease(frame, 4, 40);
  const path = pts.map((p, i) => `${i ? 'L' : 'M'}${p.x},${p.y}`).join(' ');

  return (
    <Stage>
      {v.caption ? <Heading>{v.caption}</Heading> : null}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <path
          d={path}
          fill="none"
          stroke={colors.panelEdge}
          strokeWidth={5}
          strokeDasharray="4 16"
          strokeLinecap="round"
          pathLength={1}
          style={{strokeDasharray: `${routeP} 1`}}
        />
      </svg>
      {v.chapters.map((c, i) => {
        const hi = c.highlight ?? c.changes > 0;
        const at = clock.revealAt(i, n);
        const p = pop(frame, at, 9);
        const r = hi ? 54 + (c.changes / max) * 46 : 40;
        const color = hi ? cycle[i % cycle.length] : colors.panelEdge;
        const pulse = hi ? 1 + 0.04 * Math.sin((frame - at) / 6) : 1;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: pts[i].x - 140,
              top: pts[i].y - r,
              width: 280,
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              transform: `scale(${p})`,
              opacity: hi ? 1 : 0.6,
            }}
          >
            <div
              style={{
                width: r * 2,
                height: r * 2,
                borderRadius: '50%',
                background: `radial-gradient(circle at 35% 30%, ${color} 0%, ${color} 45%, rgba(0,0,0,0.35) 100%)`,
                boxShadow: hi ? `0 0 ${40 * pulse}px ${color}88` : 'none',
                transform: `scale(${pulse})`,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontFamily: fonts.display,
                fontWeight: 700,
                fontSize: hi ? 46 : 30,
                color: colors.bg,
              }}
            >
              {hi ? (c.badge ?? c.changes) : ''}
            </div>
            <div style={{marginTop: 16, fontSize: 30, fontWeight: 700, textAlign: 'center', lineHeight: 1.15}}>{c.title}</div>
            {c.note && hi ? (
              <div style={{marginTop: 6, fontSize: 24, color: colors.inkDim, textAlign: 'center', opacity: ease(frame, at + 12)}}>
                {c.note}
              </div>
            ) : null}
          </div>
        );
      })}
    </Stage>
  );
};

// ---------------------------------------------------------------- claim shift

const ORDER: Status[] = ['new', 'anecdotal', 'emerging', 'settled', 'editorial', 'stale', 'removed'];
const DOT = 22;
const COLS = 9;
const MAX_DOTS = 60; // per shift; larger counts are drawn scaled down

/** Evidence buckets with dots flying between them, one wave per shift. */
export const ClaimShift: React.FC<{v: ClaimShiftVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();

  const layout = useMemo(() => {
    const used = ORDER.filter((s) => v.shifts.some((sh) => sh.from === s || sh.to === s));
    const colW = Math.min(380, 1500 / used.length);
    const startX = 960 - (colW * used.length) / 2;
    const bucket = (s: Status) => {
      const i = used.indexOf(s);
      return {x: startX + i * colW + 20, w: colW - 40};
    };
    const biggest = Math.max(...v.shifts.map((s) => s.count));
    const scale = biggest > MAX_DOTS ? MAX_DOTS / biggest : 1;
    const outSlot: Record<string, number> = {};
    const inSlot: Record<string, number> = {};
    const dots: {shift: number; j: number; from: {x: number; y: number}; to: {x: number; y: number}}[] = [];
    const slotPos = (s: Status, slot: number, top: boolean) => {
      const b = bucket(s);
      const col = slot % COLS;
      const row = Math.floor(slot / COLS);
      const gridW = COLS * DOT * 1.45;
      const x = b.x + (b.w - gridW) / 2 + col * DOT * 1.45 + DOT / 2;
      // Outgoing dots fill from the top, incoming dots from the bottom.
      const y = top ? 400 + row * DOT * 1.45 : 800 - row * DOT * 1.45;
      return {x, y};
    };
    v.shifts.forEach((sh, i) => {
      const shown = Math.max(1, Math.round(sh.count * scale));
      for (let j = 0; j < shown; j++) {
        const o = (outSlot[sh.from] = (outSlot[sh.from] ?? -1) + 1);
        const t = (inSlot[sh.to] = (inSlot[sh.to] ?? -1) + 1);
        dots.push({shift: i, j, from: slotPos(sh.from, o, true), to: slotPos(sh.to, t, false)});
      }
    });
    return {used, bucket, dots, scale};
  }, [v.shifts]);

  const starts = v.shifts.map((s, i) => clock.revealAt(i, v.shifts.length, s.cue));
  const progressOf = (shift: number) => ease(frame, starts[shift] + 6, 30);
  const delta = (s: Status) =>
    v.shifts.reduce((acc, sh, i) => {
      const moved = Math.round(sh.count * progressOf(i));
      return acc + (sh.to === s ? moved : 0) - (sh.from === s ? moved : 0);
    }, 0);

  return (
    <Stage>
      <Heading>{v.caption ?? 'Where the evidence moved'}</Heading>
      {layout.used.map((s, i) => {
        const b = layout.bucket(s);
        const p = pop(frame, 4 + i * 4);
        const d = delta(s);
        return (
          <div
            key={s}
            style={{
              position: 'absolute',
              left: b.x,
              top: 300,
              width: b.w,
              height: 540,
              borderRadius: 26,
              border: `4px solid ${statusColor[s]}`,
              background: `${statusColor[s]}14`,
              transform: `scaleY(${p})`,
              transformOrigin: 'bottom',
            }}
          >
            <div
              style={{
                textAlign: 'center',
                marginTop: 18,
                fontFamily: fonts.display,
                fontWeight: 700,
                fontSize: 40,
                color: statusColor[s],
              }}
            >
              {statusLabel[s]}
            </div>
            <div
              style={{
                position: 'absolute',
                bottom: -78,
                width: '100%',
                textAlign: 'center',
                fontFamily: fonts.display,
                fontWeight: 700,
                fontSize: 52,
                color: d > 0 ? colors.mint : d < 0 ? colors.coral : colors.inkDim,
              }}
            >
              {d > 0 ? `+${d}` : d}
            </div>
          </div>
        );
      })}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        {layout.dots.map((d, k) => {
          const sh = v.shifts[d.shift];
          const appear = pop(frame, starts[d.shift] - 4 + (d.j % 12));
          const t = ease(frame, starts[d.shift] + 6 + d.j * 0.6, 24);
          const e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
          const cx = interpolate(e, [0, 1], [d.from.x, d.to.x]);
          const lift = Math.sin(Math.PI * e) * (140 + (d.j % 7) * 12);
          const cy = interpolate(e, [0, 1], [d.from.y, d.to.y]) - lift;
          const color = e > 0.5 ? statusColor[sh.to] : statusColor[sh.from];
          return <circle key={k} cx={cx} cy={cy} r={(DOT / 2) * appear} fill={color} />;
        })}
      </svg>
      {(() => {
        // Toast naming the shift currently in flight.
        let cur = -1;
        starts.forEach((s, i) => (frame >= s ? (cur = i) : null));
        const sh = v.shifts[cur];
        if (!sh) return null;
        const p = pop(frame, starts[cur]);
        return (
          <div
            key={cur}
            style={{
              position: 'absolute',
              left: 120,
              top: 236,
              fontSize: 32,
              fontWeight: 700,
              transform: `translateY(${(1 - p) * 20}px)`,
              opacity: Math.min(1, p),
            }}
          >
            <span style={{color: statusColor[sh.from]}}>{statusLabel[sh.from]}</span>
            {' → '}
            <span style={{color: statusColor[sh.to]}}>{statusLabel[sh.to]}</span>
            <span style={{color: colors.ink}}> · {sh.count}</span>
            {sh.label ? <span style={{color: colors.inkDim, fontWeight: 500}}> · {sh.label}</span> : null}
          </div>
        );
      })()}
      {layout.scale < 1 ? (
        <div style={{position: 'absolute', right: 300, top: 262, fontSize: 24, color: colors.inkDim}}>
          each dot ≈ {Math.round(1 / layout.scale)} claims
        </div>
      ) : null}
    </Stage>
  );
};

// --------------------------------------------------------------- before/after

const fit = (s: string) => (s.length > 260 ? 34 : s.length > 160 ? 40 : s.length > 90 ? 46 : 54);

/** Old wording gets struck through, new wording types itself in. */
export const BeforeAfter: React.FC<{v: BeforeAfterVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();
  const strikeAt = clock.audioStart + clock.audioFrames * 0.25;
  const afterAt = clock.audioStart + clock.audioFrames * 0.4;
  const strike = ease(frame, strikeAt, 18);
  const afterIn = pop(frame, afterAt);
  const cps = Math.max(40, v.after.length / ((clock.audioFrames * 0.45) / 30));
  const shown = typed(v.after, frame, afterAt + 8, cps);
  const panel = (accent: string): React.CSSProperties => ({
    flex: 1,
    background: colors.panel,
    border: `4px solid ${accent}`,
    borderRadius: 26,
    padding: '34px 40px',
    position: 'relative',
  });
  const tag = (txt: string, bg: string) => (
    <div
      style={{
        position: 'absolute',
        top: -30,
        left: 30,
        background: bg,
        color: colors.bg,
        fontFamily: fonts.display,
        fontWeight: 700,
        fontSize: 32,
        padding: '6px 22px',
        borderRadius: 999,
      }}
    >
      {txt}
    </div>
  );
  return (
    <Stage>
      <Heading>{v.label ?? v.chapter}</Heading>
      {v.label ? (
        <div style={{marginTop: -30, marginBottom: 30, fontSize: 32, color: colors.inkDim}}>📖 {v.chapter}</div>
      ) : null}
      <div style={{display: 'flex', gap: 60, alignItems: 'stretch', marginTop: 20}}>
        <div style={{...panel(colors.coral), opacity: 1 - strike * 0.45, transform: `scale(${pop(frame, 6)})`}}>
          {tag((v.beforeTag ?? 'Before').toUpperCase(), colors.coral)}
          <div style={{fontSize: fit(v.before), lineHeight: 1.3, position: 'relative', color: colors.inkDim}}>
            {v.before}
            <svg style={{position: 'absolute', inset: 0, width: '100%', height: '100%', overflow: 'visible'}}>
              <line x1="0" y1="10%" x2={`${strike * 100}%`} y2="90%" stroke={colors.coral} strokeWidth={8} strokeLinecap="round" />
            </svg>
          </div>
        </div>
        <div style={{display: 'flex', alignItems: 'center', opacity: afterIn}}>
          <Emoji size={80}>➡️</Emoji>
        </div>
        <div style={{...panel(colors.mint), transform: `translateX(${(1 - afterIn) * 200}px)`, opacity: Math.min(1, afterIn * 1.5)}}>
          {tag((v.afterTag ?? 'After').toUpperCase(), colors.mint)}
          <div style={{fontSize: fit(v.after), lineHeight: 1.3, fontWeight: 500}}>
            {shown}
            <span style={{opacity: shown.length < v.after.length ? 1 : 0, color: colors.mint}}>▌</span>
          </div>
        </div>
      </div>
    </Stage>
  );
};

// --------------------------------------------------------------- flow diagram

const NODE_W = 300;
const NODE_H = 120;
const MAX_PER_ROW = 4;

/** Boxes-and-arrows diagram, laid out left-to-right by dependency depth. */
export const FlowDiagram: React.FC<{v: FlowDiagramVisual}> = ({v}) => {
  const frame = useCurrentFrame();
  const clock = useClock();

  const layout = useMemo(() => {
    const layer: Record<string, number> = {};
    v.nodes.forEach((n) => (layer[n.id] = 0));
    // Longest-path layering; bounded passes so a cycle can't loop forever.
    for (let pass = 0; pass < v.nodes.length; pass++) {
      let changed = false;
      for (const e of v.edges) {
        if (layer[e.from] === undefined || layer[e.to] === undefined) continue;
        if (layer[e.to] < layer[e.from] + 1 && layer[e.from] + 1 < v.nodes.length) {
          layer[e.to] = layer[e.from] + 1;
          changed = true;
        }
      }
      if (!changed) break;
    }
    const layers = Math.max(...Object.values(layer)) + 1;
    const byLayer: string[][] = Array.from({length: layers}, () => []);
    v.nodes.forEach((n) => byLayer[layer[n.id]].push(n.id));
    const top = v.title ? 300 : 200;
    const bottom = 770; // clear of the mascot (bottom-right) and captions
    const pos: Record<string, {x: number; y: number}> = {};
    const chain = byLayer.every((ids) => ids.length === 1);
    if (chain && layers > MAX_PER_ROW) {
      // A long linear chain wraps onto rows of at most MAX_PER_ROW, each read
      // left to right, so boxes and edge labels keep room to breathe.
      const rows = Math.ceil(layers / MAX_PER_ROW);
      const perRow = Math.ceil(layers / rows);
      const colX = (c: number) => 120 + NODE_W / 2 + (c * (1680 - NODE_W)) / (perRow - 1);
      byLayer.forEach((ids, li) => {
        const r = Math.floor(li / perRow);
        const y = rows === 1 ? (top + bottom) / 2 : top + 40 + NODE_H / 2 + (r * (bottom - top - 80 - NODE_H)) / (rows - 1);
        pos[ids[0]] = {x: colX(li % perRow), y};
      });
    } else {
      byLayer.forEach((ids, li) => {
        const x = layers === 1 ? 960 : 120 + NODE_W / 2 + (li * (1680 - NODE_W)) / (layers - 1);
        ids.forEach((id, k) => {
          const y = ids.length === 1 ? (top + bottom) / 2 : top + NODE_H / 2 + (k * (bottom - top - NODE_H)) / (ids.length - 1);
          pos[id] = {x, y};
        });
      });
    }
    const order = [...v.nodes].sort((a, b) => layer[a.id] - layer[b.id]);
    return {pos, order};
  }, [v.nodes, v.edges, v.title]);

  const revealOf: Record<string, number> = {};
  layout.order.forEach((n, i) => (revealOf[n.id] = clock.revealAt(i, layout.order.length, n.cue)));

  return (
    <Stage>
      {v.title ? <Heading>{v.title}</Heading> : null}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill={colors.inkDim} />
          </marker>
        </defs>
        {v.edges.map((e, i) => {
          const a = layout.pos[e.from];
          const b = layout.pos[e.to];
          if (!a || !b) return null;
          const forward = b.x > a.x + NODE_W / 2; // next column (any row): side to side
          const down = !forward && b.y > a.y + NODE_H / 2;
          const x1 = forward ? a.x + NODE_W / 2 : a.x;
          const y1 = forward ? a.y : down ? a.y + NODE_H / 2 : a.y + NODE_H / 2;
          const x2 = forward ? b.x - NODE_W / 2 - 6 : b.x;
          const y2 = forward ? b.y : b.y - NODE_H / 2 - 6;
          const mx = (x1 + x2) / 2;
          const d = forward
            ? `M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`
            : down
              ? `M${x1},${y1} C${x1},${y1 + 140} ${x2},${y2 - 140} ${x2},${y2}`
              : `M${x1},${y1} C${x1 + 160},${(y1 + y2) / 2} ${x2 + 160},${(y1 + y2) / 2} ${x2},${y2}`;
          const at = Math.max(revealOf[e.from] ?? 0, (revealOf[e.to] ?? 0) - 10);
          const p = ease(frame, at, 16);
          return (
            <g key={i}>
              <path
                d={d}
                fill="none"
                stroke={colors.inkDim}
                strokeWidth={5}
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1 - p}
                markerEnd={p > 0.95 ? 'url(#arrow)' : undefined}
              />
              {e.label ? (
                <text
                  x={mx}
                  y={(y1 + y2) / 2 - 16}
                  textAnchor="middle"
                  fill={colors.orange}
                  fontSize={26}
                  fontFamily={fonts.body}
                  fontWeight={700}
                  opacity={ease(frame, at + 10)}
                >
                  {e.label}
                </text>
              ) : null}
            </g>
          );
        })}
      </svg>
      {v.nodes.map((n, i) => {
        const p = pop(frame, revealOf[n.id]);
        const c = layout.pos[n.id];
        return (
          <div
            key={n.id}
            style={{
              position: 'absolute',
              left: c.x - NODE_W / 2,
              top: c.y - NODE_H / 2,
              width: NODE_W,
              height: NODE_H,
              borderRadius: 22,
              background: colors.panel,
              border: `4px solid ${cycle[i % cycle.length]}`,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: 10,
              padding: '0 16px',
              transform: `scale(${p})`,
              fontSize: n.label.length > 22 ? 26 : 32,
              fontWeight: 700,
              textAlign: 'center',
              lineHeight: 1.15,
            }}
          >
            {n.icon ? <Emoji size={40}>{n.icon}</Emoji> : null}
            <span>{n.label}</span>
          </div>
        );
      })}
    </Stage>
  );
};
