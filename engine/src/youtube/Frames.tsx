import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, staticFile, useCurrentFrame} from 'remotion';
import type {CalculateMetadataFunction} from 'remotion';
import {FPS, CREAM, GOLD, RED, INK, anton, inter, ramp, pop, lerp} from './theme';

type Label = {t: string; s?: string};
type Word = {w: string; t: number};
type Beat = {
  img: string;
  text: string;
  dur: number;
  audio: string;
  words: Word[];
  clock?: string | null;
  big?: Label;
  count?: {n: number; pre?: string; post?: string; s?: string};
  tag?: Label;
  pin?: Label;
  chapter?: {n: string; t: string};
  choice?: {n: number; q: string; a: string; b: string};
  verdict?: {on: number; rows: [string, string][]};
};
export type FramesProps = {beats: Beat[]; deadline: string};

const pad = (n: number) => String(n).padStart(2, '0');
const toMin = (c: string) => {
  const [h, m] = c.split(':').map(Number);
  return h * 60 + m;
};
const ampm = (m: number) => `${(Math.floor(m / 60) + 11) % 12 + 1}:${pad(m % 60)} ${m < 720 ? 'AM' : 'PM'}`;
const shadow = '0 5px 0 #000, 0 0 30px rgba(0,0,0,.8)';

const plan = (beats: Beat[]) => {
  let from = 0;
  let clock: string | null = null;
  let since = 0;
  return beats.map((b) => {
    const frames = Math.max(1, Math.round(b.dur * FPS));
    if (b.clock !== undefined && b.clock !== clock) {
      clock = b.clock;
      since = from;
    }
    const r = {b, from, frames, clock, since, fresh: since === from && clock !== null};
    from += frames;
    return r;
  });
};
type Planned = ReturnType<typeof plan>[number];

export const framesMeta: CalculateMetadataFunction<FramesProps> = ({props}) => ({
  durationInFrames: Math.max(1, plan(props.beats).reduce((s, r) => s + r.frames, 0)),
});

const Hud: React.FC<{r: Planned; frame: number; deadline: string}> = ({r, frame, deadline}) => {
  const m = toMin(r.clock as string);
  const leftMin = (toMin(deadline) - m + 1440) % 1440;
  const s = Math.max(0, Math.floor(leftMin * 60 - (r.from + frame - r.since) / FPS));
  const text = `${Math.floor(s / 3600)}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`;
  const k = r.fresh ? pop(frame, 0.05) : 1;
  return (
    <div style={{position: 'absolute', right: 64, top: 44, textAlign: 'right', transform: `scale(${lerp(1.5, 1, k)})`, transformOrigin: 'top right'}}>
      <div style={{display: 'inline-block', background: INK, color: CREAM, fontFamily: anton, fontSize: 40, padding: '2px 16px 6px'}}>{ampm(m)}</div>
      <div style={{fontFamily: anton, fontSize: 96, lineHeight: 1.05, color: s === 0 ? RED : GOLD, textShadow: shadow}}>
        {text.split('').map((c, i) => (
          <span key={i} style={{display: 'inline-block', width: c === ':' ? '0.3em' : '0.5em', textAlign: 'center'}}>
            {c}
          </span>
        ))}
      </div>
      <div style={{fontFamily: inter, fontWeight: 800, fontSize: 20, letterSpacing: 4, color: CREAM, textShadow: '0 2px 6px #000'}}>UNTIL SHE SINKS</div>
    </div>
  );
};

const Card: React.FC<{l: Label; k: number; pin?: boolean}> = ({l, k, pin}) => (
  <div style={{position: 'absolute', left: 64, bottom: 170, display: 'flex', alignItems: 'center', gap: 16, transform: `translateY(${(1 - k) * 260}px)`}}>
    {pin && (
      <svg width={64} height={84} viewBox="0 0 64 84">
        <path d="M32 82 C32 82 4 48 4 30 A28 28 0 0 1 60 30 C60 48 32 82 32 82 Z" fill={RED} stroke={INK} strokeWidth={4} />
        <circle cx={32} cy={30} r={11} fill={CREAM} />
      </svg>
    )}
    <div style={{background: CREAM, border: `4px solid ${INK}`, boxShadow: '0 8px 0 rgba(0,0,0,.45)', padding: '10px 24px 12px'}}>
      <div style={{fontFamily: anton, fontSize: 58, lineHeight: 1.05, color: INK}}>{l.t}</div>
      {l.s && <div style={{fontFamily: inter, fontWeight: 800, fontSize: 20, letterSpacing: 3, color: RED, marginTop: 4}}>{l.s}</div>}
    </div>
  </div>
);

const Center: React.FC<{main: string; sub?: string; k: number}> = ({main, sub, k}) => (
  <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: '0 140px', transform: `scale(${lerp(0.6, 1, k)})`, opacity: Math.min(1, k * 2)}}>
    <div style={{fontFamily: anton, fontSize: main.length > 20 ? 104 : 150, lineHeight: 1.05, color: GOLD, textShadow: shadow}}>{main}</div>
    {sub && <div style={{marginTop: 18, background: RED, color: CREAM, fontFamily: inter, fontWeight: 800, fontSize: 30, letterSpacing: 4, padding: '8px 26px'}}>{sub}</div>}
  </AbsoluteFill>
);

const Chapter: React.FC<{c: {n: string; t: string}; t: number}> = ({c, t}) => {
  const k = ramp(t, 0.1, 0.5, Easing.out(Easing.cubic)) - ramp(t, 3.4, 3.8, Easing.in(Easing.cubic));
  return (
    <div style={{position: 'absolute', left: 64, top: 52, transform: `translateX(${(k - 1) * 900}px)`}}>
      <div style={{display: 'inline-block', background: RED, color: CREAM, fontFamily: inter, fontWeight: 800, fontSize: 22, letterSpacing: 5, padding: '6px 18px'}}>CHAPTER {c.n}</div>
      <div style={{fontFamily: anton, fontSize: 72, lineHeight: 1.1, color: CREAM, textShadow: shadow}}>{c.t}</div>
    </div>
  );
};

const Choice: React.FC<{c: NonNullable<Beat['choice']>; t: number; dur: number; frame: number}> = ({c, t, dur, frame}) => {
  const k = pop(frame, 0.15);
  const left = 1 - ramp(t, 0.4, dur - 0.2);
  const opt = (letter: string, s: string, i: number) => (
    <div style={{flex: 1, display: 'flex', alignItems: 'center', gap: 18, background: 'rgba(18,14,16,.88)', border: `3px solid ${CREAM}`, padding: '14px 22px', transform: `translateY(${(1 - pop(frame, 0.5 + i * 0.25)) * 300}px)`}}>
      <div style={{fontFamily: anton, fontSize: 52, color: INK, background: GOLD, width: 66, textAlign: 'center'}}>{letter}</div>
      <div style={{fontFamily: anton, fontSize: 50, color: CREAM}}>{s}</div>
    </div>
  );
  return (
    <div style={{position: 'absolute', left: 120, right: 120, bottom: 160}}>
      <div style={{transform: `scale(${lerp(0.7, 1, k)})`, transformOrigin: 'bottom left', opacity: Math.min(1, k * 2)}}>
        <div style={{display: 'inline-block', background: RED, color: CREAM, fontFamily: inter, fontWeight: 800, fontSize: 26, letterSpacing: 5, padding: '6px 20px'}}>CHOICE {c.n} OF 3</div>
        <div style={{fontFamily: anton, fontSize: 84, lineHeight: 1.1, color: CREAM, textShadow: shadow, margin: '6px 0 14px'}}>{c.q}</div>
      </div>
      <div style={{display: 'flex', gap: 28}}>
        {opt('A', c.a, 0)}
        {opt('B', c.b, 1)}
      </div>
      <div style={{height: 10, marginTop: 16, background: 'rgba(0,0,0,.6)'}}>
        <div style={{height: '100%', width: `${left * 100}%`, background: left < 0.25 ? RED : GOLD}} />
      </div>
    </div>
  );
};

const Verdict: React.FC<{v: NonNullable<Beat['verdict']>; frame: number}> = ({v, frame}) => (
  <div style={{position: 'absolute', right: 64, top: 200, width: 900, display: 'flex', flexDirection: 'column', gap: 18}}>
    {v.rows.map(([a, b], i) => {
      const on = i === v.on;
      const k = on ? pop(frame, 0.1) : 1;
      return (
        <div key={i} style={{background: on ? CREAM : 'rgba(18,14,16,.82)', border: `4px solid ${on ? RED : 'rgba(243,230,200,.4)'}`, padding: '14px 24px', opacity: i > v.on ? 0.35 : 1, transform: `scale(${lerp(0.85, on ? 1.03 : 1, k)})`, transformOrigin: 'right center'}}>
          <div style={{fontFamily: inter, fontWeight: 800, fontSize: 22, letterSpacing: 4, color: on ? RED : GOLD}}>CHOICE {a}</div>
          <div style={{fontFamily: anton, fontSize: 48, lineHeight: 1.1, color: on ? INK : CREAM}}>{b}</div>
        </div>
      );
    })}
  </div>
);

const chunks = (words: Word[]) => {
  const g: number[][] = [[]];
  words.forEach((w, i) => {
    const cur = g[g.length - 1];
    cur.push(i);
    if (cur.length >= 6 || (/[.,?!;:]$/.test(w.w) && cur.length >= 2)) g.push([]);
  });
  return g.filter((x) => x.length);
};

const Captions: React.FC<{words: Word[]; t: number}> = ({words, t}) => {
  let cur = 0;
  words.forEach((w, i) => {
    if (w.t <= t) cur = i;
  });
  const g = chunks(words).find((c) => c.includes(cur)) ?? [];
  return (
    <div style={{position: 'absolute', bottom: 56, left: 80, right: 80, textAlign: 'center', fontFamily: inter, fontWeight: 800, fontSize: 54, textShadow: '0 4px 0 #000, 0 0 22px rgba(0,0,0,.9)'}}>
      {g.map((i) => (
        <span key={i} style={{display: 'inline-block', margin: '0 9px', color: i === cur ? GOLD : i < cur ? '#fff' : 'rgba(255,255,255,.5)', transform: `scale(${i === cur ? 1.08 : 1})`}}>
          {words[i].w}
        </span>
      ))}
    </div>
  );
};

const BeatView: React.FC<{r: Planned; deadline: string}> = ({r, deadline}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const dur = r.frames / FPS;
  const b = r.b;
  const k = pop(frame, 0.2);
  const cnt = b.count;
  const n = cnt ? Math.round(cnt.n * ramp(t, 0.2, 1.6, Easing.out(Easing.cubic))).toLocaleString('en-US') : '';
  return (
    <AbsoluteFill style={{background: INK}}>
      <Img src={staticFile(`frames/${b.img}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 60%, rgba(0,0,0,.45) 100%)'}} />
      {(b.big || cnt) && <AbsoluteFill style={{background: 'rgba(0,0,0,.35)', opacity: Math.min(1, k)}} />}
      {r.clock && <Hud r={r} frame={frame} deadline={deadline} />}
      {b.chapter && <Chapter c={b.chapter} t={t} />}
      {b.big && <Center main={b.big.t} sub={b.big.s} k={k} />}
      {cnt && <Center main={`${cnt.pre ?? ''}${n}${cnt.post ?? ''}`} sub={cnt.s} k={k} />}
      {b.tag && <Card l={b.tag} k={pop(frame, 0.3)} />}
      {b.pin && <Card l={b.pin} k={pop(frame, 0.3)} pin />}
      {b.choice && <Choice c={b.choice} t={t} dur={dur} frame={frame} />}
      {b.verdict && <Verdict v={b.verdict} frame={frame} />}
      <Captions words={b.words} t={t} />
      <Audio src={staticFile(b.audio)} />
    </AbsoluteFill>
  );
};

export const Frames: React.FC<FramesProps> = ({beats, deadline}) => (
  <AbsoluteFill style={{background: INK}}>
    {plan(beats).map((r, i) => (
      <Sequence key={i} from={r.from} durationInFrames={r.frames}>
        <BeatView r={r} deadline={deadline} />
      </Sequence>
    ))}
  </AbsoluteFill>
);

export const FrameThumb: React.FC = () => (
  <AbsoluteFill style={{background: INK}}>
    <Img src={staticFile('frames/thumb.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
    <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(18,14,16,0) 40%, rgba(18,14,16,0.8) 78%)'}} />
    <div style={{position: 'absolute', right: 70, top: 110, textAlign: 'right'}}>
      <div style={{display: 'inline-block', background: GOLD, color: INK, fontFamily: inter, fontWeight: 800, fontSize: 40, letterSpacing: 4, padding: '8px 26px'}}>TITANIC · 1912</div>
      <div style={{fontFamily: anton, fontSize: 400, lineHeight: 0.95, color: GOLD, WebkitTextStroke: `10px ${INK}`, marginTop: 10}}>2:40</div>
      <div style={{display: 'inline-block', marginTop: 24, background: RED, color: CREAM, fontFamily: anton, fontSize: 96, lineHeight: 1.2, padding: '4px 30px 10px'}}>TO GET OFF</div>
    </div>
  </AbsoluteFill>
);
