import React from 'react';
import {useAudioData, visualizeAudio} from '@remotion/media-utils';
import {interpolate, staticFile, useCurrentFrame} from 'remotion';
import {colors, FPS} from '../theme';

type Props = {audio: string | null; audioStart: number};

/** The narrator, in the bottom-right corner of every scene. */
export const Mascot: React.FC<Props> = ({audio, audioStart}) =>
  audio ? <MascotWithAudio audio={audio} audioStart={audioStart} /> : <MascotBody mouth={0} />;

const MascotWithAudio: React.FC<{audio: string; audioStart: number}> = ({audio, audioStart}) => {
  const frame = useCurrentFrame();
  const data = useAudioData(staticFile(audio));
  let mouth = 0;
  const local = frame - audioStart;
  if (data && local >= 0 && local / FPS < data.durationInSeconds) {
    const bins = visualizeAudio({audioData: data, frame: local, fps: FPS, numberOfSamples: 16});
    const loud = (bins[0] + bins[1] + bins[2] + bins[3]) / 4;
    mouth = Math.min(1, loud * 4.5);
  }
  return <MascotBody mouth={mouth} />;
};

const C = {
  shell: '#F4EBDC',
  shellShade: '#DCCFBB',
  line: colors.outline,
  visor: '#101216',
  metal: '#B9BEC7',
  metalDark: '#7D838E',
  hoodie: '#22232A',
  hoodieShade: '#15161B',
  mouth: '#3A0F12',
  tongue: '#F0525A',
};

/**
 * The narrator, drawn after the robot in the logo: cream helmet head with a
 * black visor and glowing cyan happy-arc eyes, silver ear pods, a black
 * hoodie and orange backpack straps. The mouth opens with the narration's
 * loudness; it blinks, bobs and tilts.
 */
const MascotBody: React.FC<{mouth: number}> = ({mouth}) => {
  const frame = useCurrentFrame();
  const bob = Math.sin(frame / 9) * 6;
  const tilt = Math.sin(frame / 37) * 4;
  // Blink for 4 frames roughly every 3.3 seconds: the eye arcs flatten.
  const blink = frame % 100 >= 96;
  const glow = 0.75 + 0.25 * Math.abs(Math.sin(frame / 14));
  const open = interpolate(mouth, [0, 1], [0, 26]);
  const eyeArc = (cx: number) =>
    blink ? `M ${cx - 15} 82 L ${cx + 15} 82` : `M ${cx - 15} 88 Q ${cx} 66 ${cx + 15} 88`;

  return (
    <div
      style={{
        position: 'absolute',
        right: 56,
        bottom: 40 + bob,
        width: 200,
        height: 250,
        transform: `rotate(${tilt}deg)`,
        transformOrigin: '50% 90%',
        filter: 'drop-shadow(0 18px 30px rgba(0,0,0,0.45))',
      }}
    >
      <svg width={200} height={250} viewBox="0 0 200 250">
        {/* backpack peeking over the right shoulder, as in the logo */}
        <rect x={120} y={146} width={74} height={104} rx={24} fill={colors.orange} stroke={C.line} strokeWidth={4} />
        <path d="M 126 170 Q 158 156 190 168" fill="none" stroke={colors.orangeDeep} strokeWidth={6} strokeLinecap="round" />
        <rect x={150} y={176} width={10} height={16} rx={2} fill={C.metal} stroke={C.line} strokeWidth={2} />
        {/* hoodie */}
        <path
          d="M 22 250 L 30 206 Q 40 184 72 178 L 128 178 Q 160 184 170 206 L 178 250 Z"
          fill={C.hoodie}
          stroke={C.line}
          strokeWidth={4}
          strokeLinejoin="round"
        />
        <path d="M 70 180 Q 100 206 130 180" fill={C.hoodieShade} stroke={C.line} strokeWidth={3} />
        <line x1={100} y1={196} x2={100} y2={250} stroke={C.metal} strokeWidth={3} />
        <line x1={88} y1={200} x2={86} y2={222} stroke={C.metal} strokeWidth={3} strokeLinecap="round" />
        <line x1={112} y1={200} x2={114} y2={222} stroke={C.metal} strokeWidth={3} strokeLinecap="round" />
        {/* backpack straps */}
        <path d="M 52 186 Q 44 214 46 250" fill="none" stroke={colors.orange} strokeWidth={13} />
        <path d="M 148 186 Q 156 214 154 250" fill="none" stroke={colors.orange} strokeWidth={13} />
        <rect x={38} y={214} width={18} height={10} rx={2} fill={C.metal} stroke={C.line} strokeWidth={2} />
        <rect x={144} y={214} width={18} height={10} rx={2} fill={C.metal} stroke={C.line} strokeWidth={2} />
        {/* neck */}
        <rect x={86} y={160} width={28} height={22} rx={4} fill={C.metal} stroke={C.line} strokeWidth={3} />
        <line x1={86} y1={171} x2={114} y2={171} stroke={C.metalDark} strokeWidth={3} />
        {/* ear pods */}
        <circle cx={26} cy={92} r={22} fill={C.metal} stroke={C.line} strokeWidth={4} />
        <circle cx={26} cy={92} r={11} fill={C.metalDark} stroke={C.line} strokeWidth={2} />
        <circle cx={174} cy={92} r={22} fill={C.metal} stroke={C.line} strokeWidth={4} />
        <circle cx={174} cy={92} r={11} fill={C.metalDark} stroke={C.line} strokeWidth={2} />
        {/* head */}
        <rect x={34} y={20} width={132} height={146} rx={46} fill={C.shell} stroke={C.line} strokeWidth={4} />
        <path d="M 40 120 Q 100 172 160 120 L 160 128 Q 150 162 100 164 Q 50 162 40 128 Z" fill={C.shellShade} />
        <rect x={34} y={20} width={132} height={146} rx={46} fill="none" stroke={C.line} strokeWidth={4} />
        <path d="M 62 34 Q 80 26 100 27" fill="none" stroke="#FFFFFF" strokeWidth={5} strokeLinecap="round" opacity={0.8} />
        {/* visor */}
        <rect x={44} y={50} width={112} height={60} rx={28} fill={C.visor} stroke={C.line} strokeWidth={3} />
        <path d="M 58 60 Q 70 54 86 55" fill="none" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" opacity={0.35} />
        {/* eyes: glowing happy arcs */}
        <g opacity={glow} style={{filter: `drop-shadow(0 0 6px ${colors.sky})`}}>
          <path d={eyeArc(76)} fill="none" stroke={colors.sky} strokeWidth={8} strokeLinecap="round" />
          <path d={eyeArc(124)} fill="none" stroke={colors.sky} strokeWidth={8} strokeLinecap="round" />
        </g>
        {/* mouth */}
        {open < 3 ? (
          <path d="M 84 128 Q 100 142 116 128" fill="none" stroke={C.line} strokeWidth={5} strokeLinecap="round" />
        ) : (
          <g>
            <path
              d={`M 80 124 Q 100 ${124 + open * 0.25} 120 124 Q 118 ${126 + open} 100 ${127 + open} Q 82 ${126 + open} 80 124 Z`}
              fill={C.mouth}
              stroke={C.line}
              strokeWidth={4}
              strokeLinejoin="round"
            />
            <ellipse cx={100} cy={124 + open * 0.8} rx={11} ry={Math.max(2, open * 0.3)} fill={C.tongue} />
          </g>
        )}
      </svg>
    </div>
  );
};
