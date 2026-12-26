import React from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { siClaude, siGithub, siGmail, siGoogledrive, siNotion } from "simple-icons";
import timeline from "./timeline_reel1.json";
import { RouteMap } from "./RouteMap";
import { CLAY, CLAY_DEEP, CLAY_LIGHT, INK, PAPER, fps } from "./theme";

const words = timeline.words;
const segs = timeline.segStarts;
const fw = (text: string, nth = 0) =>
  Math.round(words.filter((w) => w.w.replace(/[,.]/g, "") === text)[nth].s * fps);

const BEATS = {
  obsessed: fw("obsessed"),
  useClaude: fw("use"),
  dont: fw("don't"),
  fourth: fw("4th"),
  bits: fw("BITS"),
  withClaude: fw("Claude", 1),
  teach: fw("teach"),
  how: fw("how", 1),
  interested: fw("interested"),
  larping: fw("larping"),
  internships: fw("internships"),
  research: fw("research"),
  hackathons: fw("hackathons"),
  follow: fw("follow"),
  see: fw("see"),
};

const WIPES: [number, string][] = [
  [segs[1], CLAY],
  [segs[3], INK],
  [segs[6], CLAY],
  [segs[8], INK],
];

const Background: React.FC = () => {
  const f = useCurrentFrame();
  const layers = WIPES.filter(([at]) => f >= at);
  return (
    <AbsoluteFill style={{ background: INK }}>
      {layers.map(([at, color]) => {
        const p = interpolate(f, [at, at + 9], [-30, 130], {
          extrapolateRight: "clamp",
          easing: Easing.out(Easing.cubic),
        });
        return (
          <AbsoluteFill
            key={at}
            style={{
              background: color,
              clipPath: `polygon(0 0, ${p + 30}% 0, ${p}% 100%, 0 100%)`,
            }}
          />
        );
      })}
      <AbsoluteFill
        style={{
          background: `linear-gradient(118deg, rgba(255,214,170,${0.15 + 0.02 * Math.sin(f / 30)}) 0%, rgba(255,214,170,0) 52%, rgba(20,8,2,0.28) 100%)`,
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage: `url(${staticFile("grain.png")})`,
          backgroundPosition: `${(f * 37) % 256}px ${(f * 91) % 256}px`,
        }}
      />
    </AbsoluteFill>
  );
};

type Line = { text: string; size: number; color?: string };
const measure = document.createElement("canvas").getContext("2d") as CanvasRenderingContext2D;
const fitted = (text: string, size: number) => {
  measure.font = "400 100px Tanker";
  const width = measure.measureText(text).width + text.length * 1.5;
  return Math.min(size, Math.floor((930 / width) * 100));
};

const Slam: React.FC<{
  from: number;
  to: number;
  y: number;
  lines: Line[];
  gap?: number;
}> = ({ from, to, y, lines, gap = 6 }) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  const s = spring({ frame: f - from, fps, config: { damping: 15, stiffness: 240, mass: 0.6 } });
  return (
    <div
      style={{
        position: "absolute",
        top: y,
        left: 60,
        right: 60,
        textAlign: "center",
        transform: `scale(${interpolate(s, [0, 1], [1.14, 1])})`,
        transformOrigin: "50% 60%",
      }}
    >
      {lines.map((l) => (
        <div
          key={l.text}
          style={{
            fontFamily: "Tanker",
            fontSize: fitted(l.text, l.size),
            lineHeight: 1.02,
            color: l.color ?? PAPER,
            letterSpacing: "0.015em",
            marginBottom: gap,
            whiteSpace: "nowrap",
          }}
        >
          {l.text}
        </div>
      ))}
    </div>
  );
};

const Mark: React.FC<{ size: number; color: string; rotate?: number; style?: React.CSSProperties }> = ({
  size,
  color,
  rotate = 0,
  style,
}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{ transform: `rotate(${rotate}deg)`, ...style }}>
    <path d={siClaude.path} fill={color} />
  </svg>
);

const Burst: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  const lf = f - from;
  const out = spring({ frame: lf, fps, config: { damping: 20, stiffness: 90 } });
  return (
    <>
      {Array.from({ length: 11 }, (_, i) => {
        const a = ((i * 360) / 11 + 12) * (Math.PI / 180);
        const r = (360 + (i % 3) * 170) * out;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 540 + Math.cos(a) * r * 1.1 - 45,
              top: 880 + Math.sin(a) * r * 1.2 - 45,
              transform: `scale(${0.55 + (i % 3) * 0.25})`,
            }}
          >
            <Mark size={90} color={i % 2 ? PAPER : INK} rotate={lf * (i % 2 ? 2.4 : -2.4) + i * 30} />
          </div>
        );
      })}
    </>
  );
};

const STAMP_AT = BEATS.hackathons + 8;

const Stamp: React.FC = () => {
  const f = useCurrentFrame();
  if (f < STAMP_AT || f >= segs[8] + 12) return null;
  const s = spring({ frame: f - STAMP_AT, fps, config: { damping: 11, stiffness: 320, mass: 0.5 } });
  return (
    <div
      style={{
        position: "absolute",
        top: 508,
        left: 0,
        right: 0,
        textAlign: "center",
        transform: `rotate(-7deg) scale(${interpolate(s, [0, 1], [2.1, 1])})`,
      }}
    >
      <span
        style={{
          fontFamily: "Tanker",
          fontSize: 92,
          letterSpacing: "0.03em",
          color: PAPER,
          background: CLAY_DEEP,
          padding: "12px 34px 6px",
          clipPath: "polygon(2% 0, 100% 3%, 98% 100%, 0 96%)",
        }}
      >
        TOTALLY LEGIT
      </span>
    </div>
  );
};

const FollowButton: React.FC = () => {
  const f = useCurrentFrame();
  const from = segs[8] + 12;
  const to = BEATS.see;
  if (f < from || f >= to) return null;
  const s = spring({ frame: f - from, fps, config: { damping: 13, stiffness: 180, mass: 0.7 } });
  const tapped = f >= BEATS.follow;
  const press = interpolate(f, [BEATS.follow - 3, BEATS.follow, BEATS.follow + 5], [1, 0.9, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <div
      style={{
        position: "absolute",
        top: 400,
        left: 0,
        right: 0,
        display: "flex",
        justifyContent: "center",
        transform: `translateY(${interpolate(s, [0, 1], [-60, 0])}px) scale(${press})`,
      }}
    >
      <div
        style={{
          fontFamily: "Satoshi",
          fontWeight: 900,
          fontSize: 104,
          color: tapped ? PAPER : INK,
          background: tapped ? CLAY : PAPER,
          padding: "30px 74px 34px",
          borderRadius: 34,
          lineHeight: 1,
        }}
      >
        {tapped ? "Following" : "Follow"}
      </div>
    </div>
  );
};

const PERSON: { at: number; scale: number; y: number }[] = [
  { at: segs[0], scale: 1.12, y: 0 },
  { at: segs[1], scale: 1.2, y: 0 },
  { at: segs[2], scale: 1.2, y: 0 },
  { at: segs[3], scale: 1.13, y: 0 },
  { at: segs[4], scale: 1.0, y: 40 },
  { at: segs[6], scale: 1.14, y: 0 },
  { at: segs[7], scale: 1.2, y: 0 },
  { at: segs[8], scale: 1.12, y: 0 },
];

const Person: React.FC = () => {
  const f = useCurrentFrame();
  let idx = 0;
  PERSON.forEach((p, i) => {
    if (f >= p.at) idx = i;
  });
  const cur = PERSON[idx];
  const prev = PERSON[Math.max(idx - 1, 0)];
  const s = spring({ frame: f - cur.at, fps, config: { damping: 18, stiffness: 170, mass: 0.7 } });
  const drift = 1 + (f - cur.at) * 0.00035;
  const scale = interpolate(s, [0, 1], [prev.scale, cur.scale]) * drift;
  const y = interpolate(s, [0, 1], [prev.y, cur.y]);
  return (
    <>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="tightEdge" colorInterpolationFilters="sRGB">
          <feComponentTransfer>
            <feFuncA type="linear" slope={1.7} intercept={-0.7} />
          </feComponentTransfer>
        </filter>
      </svg>
      <Img
        src={staticFile(`person/${String(Math.min(f, timeline.frames - 2)).padStart(5, "0")}.webp`)}
        style={{
          position: "absolute",
          width: 1080,
          height: 1920,
          transformOrigin: "50% 100%",
          transform: `translateY(${y}px) scale(${scale})`,
          filter: "url(#tightEdge)",
        }}
      />
    </>
  );
};

type Word = (typeof words)[number];
const chunks: Word[][] = [];
{
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const next = words[i + 1];
    const stop =
      !next ||
      /[,.]$/.test(w.w) ||
      next.seg !== w.seg ||
      cur.length === 3 ||
      cur.map((c) => c.w).join(" ").length + next.w.length > 22 ||
      next.s - w.e > 0.25;
    if (stop) {
      chunks.push(cur);
      cur = [];
    }
  });
}

const Captions: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / fps;
  const idx = chunks.findIndex((c, i) => t >= c[0].s && (i === chunks.length - 1 || t < chunks[i + 1][0].s));
  if (idx < 0) return null;
  const c = chunks[idx];
  const start = Math.round(c[0].s * fps);
  const s = spring({ frame: f - start, fps, config: { damping: 16, stiffness: 300, mass: 0.5 } });
  return (
    <div
      style={{
        position: "absolute",
        top: 1452,
        left: 70,
        right: 70,
        textAlign: "center",
        fontFamily: "Satoshi",
        fontWeight: 900,
        fontSize: 84,
        lineHeight: 1.05,
        transform: `translateY(${interpolate(s, [0, 1], [14, 0])}px)`,
        WebkitTextStroke: `16px ${INK}`,
        paintOrder: "stroke fill",
      }}
    >
      {c.map((w, i) => {
        const active = t >= w.s && (i === c.length - 1 || t < c[i + 1].s);
        return (
          <span key={i} style={{ color: active ? CLAY_LIGHT : PAPER }}>
            {w.w.replace(/[,.]$/, "")}
            {i < c.length - 1 ? " " : ""}
          </span>
        );
      })}
    </div>
  );
};

const SFX: [string, number, number][] = [
  ["tick", BEATS.useClaude, 0.28],
  ["pop", BEATS.dont, 0.3],
  ["whoosh", segs[1] - 3, 0.3],
  ["tick", BEATS.fourth, 0.28],
  ["tick", BEATS.bits, 0.28],
  ["pop", BEATS.obsessed, 0.42],
  ["whoosh", segs[3] - 3, 0.3],
  ["tick", BEATS.teach, 0.26],
  ["tick", BEATS.how, 0.26],
  ["whoosh", segs[4] - 3, 0.26],
  ["whoosh", segs[6] - 3, 0.3],
  ["tick", BEATS.larping, 0.3],
  ["pop", BEATS.internships, 0.28],
  ["pop", BEATS.research, 0.28],
  ["pop", BEATS.hackathons, 0.28],
  ["thud", STAMP_AT, 0.5],
  ["whoosh", segs[8] - 3, 0.26],
  ["click", BEATS.follow, 0.55],
  ["tick", BEATS.see, 0.26],
];

export const Reel: React.FC = () => (
  <AbsoluteFill style={{ background: INK, overflow: "hidden" }}>
    <Background />

    <Slam from={0} to={BEATS.useClaude} y={280} lines={[{ text: "A LOT OF PEOPLE", size: 214 }]} />
    <Slam
      from={BEATS.useClaude}
      to={BEATS.dont}
      y={222}
      lines={[
        { text: "A LOT OF PEOPLE", size: 150 },
        { text: "USE CLAUDE", size: 190, color: CLAY_LIGHT },
      ]}
    />
    <Slam
      from={BEATS.dont}
      to={segs[1]}
      y={222}
      lines={[
        { text: "DON'T ACTUALLY", size: 150 },
        { text: "KNOW HOW", size: 190, color: CLAY_LIGHT },
      ]}
    />

    <Slam from={segs[1]} to={BEATS.fourth} y={250} lines={[{ text: "HI GUYS", size: 330, color: INK }]} />
    <Slam from={BEATS.fourth} to={BEATS.bits} y={290} lines={[{ text: "4TH YEAR STUDENT", size: 200, color: INK }]} />
    <Slam
      from={BEATS.bits}
      to={BEATS.obsessed}
      y={225}
      lines={[
        { text: "4TH YEAR STUDENT", size: 124, color: INK },
        { text: "BITS HYDERABAD", size: 150, color: PAPER },
      ]}
    />
    <Burst from={BEATS.obsessed} to={segs[3]} />
    <Slam from={BEATS.obsessed} to={BEATS.withClaude} y={250} lines={[{ text: "OBSESSED", size: 340, color: INK }]} />
    <Slam
      from={BEATS.withClaude}
      to={segs[3]}
      y={225}
      lines={[
        { text: "OBSESSED", size: 150, color: INK },
        { text: "WITH CLAUDE", size: 150, color: PAPER },
      ]}
    />

    <Slam from={segs[3]} to={BEATS.teach} y={300} lines={[{ text: "HERE'S THE THING", size: 196 }]} />
    <Slam from={BEATS.teach} to={BEATS.how} y={300} lines={[{ text: "I'LL TEACH YOU", size: 220 }]} />
    <Slam
      from={BEATS.how}
      to={segs[4]}
      y={222}
      lines={[
        { text: "I'LL TEACH YOU", size: 160 },
        { text: "HOW TO USE IT", size: 160, color: CLAY_LIGHT },
      ]}
    />

    <RouteMap icons={{ claude: siClaude.path, github: siGithub.path, gmail: siGmail.path, notion: siNotion.path, drive: siGoogledrive.path }} from={segs[4]} to={segs[6] + 9} />

    <Slam from={segs[6] + 6} to={BEATS.larping} y={300} lines={[{ text: "INTERESTED IN", size: 226, color: INK }]} />
    <Slam from={BEATS.larping} to={BEATS.internships} y={240} lines={[{ text: "LARPING", size: 360, color: INK }]} />
    <Slam from={BEATS.internships} to={BEATS.research} y={250} lines={[{ text: "INTERNSHIPS", size: 170, color: INK }]} />
    <Slam
      from={BEATS.research}
      to={BEATS.hackathons}
      y={225}
      lines={[
        { text: "INTERNSHIPS", size: 100, color: INK },
        { text: "RESEARCH PAPERS", size: 100, color: INK },
      ]}
    />
    <Slam
      from={BEATS.hackathons}
      to={segs[8]}
      y={205}
      gap={0}
      lines={[
        { text: "INTERNSHIPS", size: 90, color: INK },
        { text: "RESEARCH PAPERS", size: 90, color: INK },
        { text: "HACKATHONS", size: 90, color: INK },
      ]}
    />
    <FollowButton />
    <Slam
      from={BEATS.see}
      to={timeline.frames}
      y={225}
      lines={[
        { text: "SEE YOU IN", size: 160 },
        { text: "THE NEXT ONE", size: 160, color: CLAY_LIGHT },
      ]}
    />

    <Person />
    <Stamp />
    <Captions />

    <Audio src={staticFile("voice.wav")} />
    {SFX.map(([name, at, volume]) => (
      <Sequence key={`${name}${at}`} from={Math.max(at, 0)} layout="none">
        <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
      </Sequence>
    ))}
    <Sequence from={fw("everything")} layout="none">
      <Audio src={staticFile("sfx/rise.wav")} volume={0.22} />
    </Sequence>
  </AbsoluteFill>
);
