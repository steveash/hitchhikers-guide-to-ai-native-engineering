import React from 'react';
import {useAudioData, visualizeAudio} from '@remotion/media-utils';
import {interpolate, staticFile, useCurrentFrame} from 'remotion';
import {colors, FPS} from '../theme';

type Props = {audio: string | null; audioStart: number};

/**
 * The narrator: a pocket guide-device with a face on its screen. Its mouth
 * opens with the loudness of the narration, it blinks, bobs and its antenna
 * light pulses. Sits in the bottom-right corner of every scene.
 */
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

const MascotBody: React.FC<{mouth: number}> = ({mouth}) => {
  const frame = useCurrentFrame();
  const bob = Math.sin(frame / 9) * 6;
  const tilt = Math.sin(frame / 37) * 4;
  // Blink for 4 frames roughly every 3.3 seconds.
  const blink = frame % 100 >= 96 ? 0.12 : 1;
  const glow = 0.5 + 0.5 * Math.abs(Math.sin(frame / 12));
  const mouthH = interpolate(mouth, [0, 1], [6, 34]);

  return (
    <div
      style={{
        position: 'absolute',
        right: 56,
        bottom: 40 + bob,
        width: 200,
        height: 250,
        transform: `rotate(${tilt}deg)`,
        filter: 'drop-shadow(0 18px 30px rgba(0,0,0,0.45))',
      }}
    >
      <svg width={200} height={250} viewBox="0 0 200 250">
        {/* antenna */}
        <line x1={100} y1={38} x2={100} y2={8} stroke={colors.ink} strokeWidth={5} strokeLinecap="round" />
        <circle cx={100} cy={8} r={8} fill={colors.coral} opacity={glow} />
        {/* body */}
        <rect x={14} y={36} width={172} height={200} rx={36} fill={colors.yellow} />
        <rect x={14} y={36} width={172} height={200} rx={36} fill="none" stroke="#E0B020" strokeWidth={4} />
        {/* screen */}
        <rect x={32} y={56} width={136} height={110} rx={20} fill={colors.bg} />
        {/* eyes */}
        <rect x={62} y={84 + (1 - blink) * 12} width={18} height={26 * blink} rx={9} fill={colors.sky} />
        <rect x={120} y={84 + (1 - blink) * 12} width={18} height={26 * blink} rx={9} fill={colors.sky} />
        {/* mouth */}
        {mouth < 0.12 ? (
          <path d="M 82 128 Q 100 146 118 128" fill="none" stroke={colors.coral} strokeWidth={7} strokeLinecap="round" />
        ) : (
          <rect x={84} y={128 - mouthH / 2 + 4} width={32} height={mouthH} rx={Math.min(16, mouthH / 2)} fill={colors.coral} />
        )}
        {/* buttons */}
        <circle cx={66} cy={200} r={13} fill={colors.coral} />
        <circle cx={100} cy={200} r={13} fill={colors.mint} />
        <circle cx={134} cy={200} r={13} fill={colors.sky} />
      </svg>
    </div>
  );
};
