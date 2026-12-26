import React from "react";
import { Audio, Easing, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import timeline from "./timeline_reel1.json";
import { CLAY, CLAY_LIGHT, INK, PAPER, fps } from "./theme";

type Icons = Record<"claude" | "github" | "gmail" | "notion" | "drive", string>;

const fw = (text: string, nth = 0) =>
  Math.round(timeline.words.filter((w) => w.w.replace(/[,.]/g, "") === text)[nth].s * fps);

const ROW = 640;
const TRAIL_Y = 190;
const LEFT = -420;
const SPACING = 720;
const RADIUS = 320;
const ARC = Math.PI * RADIUS;
const TURN = LEFT * -1 + SPACING * 2;

const at = {
  tokens: fw("tokens"),
  context: fw("context"),
  mcp: fw("MCPs"),
  rightUp: fw("right", 1),
  multi: fw("multi-agent"),
  orch: fw("orchestration"),
  agentic: fw("agentic AI"),
  everything: fw("everything"),
  discover: fw("discover"),
};

const lengths = {
  start: 200,
  s0: -LEFT,
  s1: -LEFT + SPACING,
  s2: TURN,
  s3: TURN + ARC,
  s4: TURN + ARC + SPACING,
  s5: TURN + ARC + SPACING * 2,
};
const END = lengths.s5 + 560;

const STOPS = [
  { x: 0, y: 0, label: "TOKENS", size: 118, lit: at.tokens },
  { x: SPACING, y: 0, label: "CONTEXT WINDOWS", size: 104, lit: at.context },
  { x: SPACING * 2, y: 0, label: "MCPs", size: 118, lit: at.mcp },
  { x: SPACING * 2, y: ROW, label: "MULTI-AGENT SYSTEMS", size: 76, lit: at.multi },
  { x: SPACING, y: ROW, label: "AGENT ORCHESTRATION", size: 76, lit: at.orch },
  { x: 0, y: ROW, label: "AGENTIC AI", size: 118, lit: at.agentic },
];

const KEYS: { arrive: number; dur: number; x: number; y: number; s: number; len: number }[] = [
  { arrive: 0, dur: 1, x: 0, y: 0, s: 1, len: lengths.start },
  { arrive: at.tokens, dur: 12, x: 0, y: 0, s: 1, len: lengths.s0 },
  { arrive: at.context, dur: 11, x: SPACING, y: 0, s: 1, len: lengths.s1 },
  { arrive: at.mcp, dur: 11, x: SPACING * 2, y: 0, s: 1, len: lengths.s2 },
  { arrive: at.multi, dur: 26, x: SPACING * 2, y: ROW, s: 1, len: lengths.s3 },
  { arrive: at.orch, dur: 11, x: SPACING, y: ROW, s: 1, len: lengths.s4 },
  { arrive: at.agentic, dur: 11, x: 0, y: ROW, s: 1, len: lengths.s5 },
  { arrive: at.everything + 20, dur: 24, x: 520, y: 330, s: 0.378, len: lengths.s5 },
];

const camera = (f: number) => {
  let cur = KEYS[0];
  for (let i = 1; i < KEYS.length; i++) {
    const k = KEYS[i];
    if (f < k.arrive - k.dur) break;
    const p = interpolate(f, [k.arrive - k.dur, k.arrive], [0, 1], {
      extrapolateRight: "clamp",
      easing: Easing.inOut(Easing.cubic),
    });
    const m = (a: number, b: number) => a + (b - a) * p;
    cur = { ...k, x: m(cur.x, k.x), y: m(cur.y, k.y), s: m(cur.s, k.s), len: m(cur.len, k.len) };
  }
  return cur;
};

const point = (len: number) => {
  if (len < TURN) return { x: LEFT + len, y: TRAIL_Y };
  if (len < TURN + ARC) {
    const a = -Math.PI / 2 + ((len - TURN) / ARC) * Math.PI;
    return { x: SPACING * 2 + Math.cos(a) * RADIUS, y: TRAIL_Y + RADIUS + Math.sin(a) * RADIUS };
  }
  return { x: SPACING * 2 - (len - TURN - ARC), y: TRAIL_Y + ROW };
};

const Spark: React.FC<{ d: string; size: number; color?: string; rotate?: number; x?: number; y?: number }> = ({
  d,
  size,
  color = CLAY,
  rotate = 0,
  x = 0,
  y = 0,
}) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    style={{
      position: "absolute",
      left: x - size / 2,
      top: y - size / 2,
      transform: `rotate(${rotate}deg)`,
      overflow: "visible",
    }}
  >
    <path d={d} fill={color} />
  </svg>
);

const pop = (lf: number, delay = 0) =>
  lf < delay ? 0 : spring({ frame: lf - delay, fps, config: { damping: 12, stiffness: 240, mass: 0.5 } });

const Tokens: React.FC<{ lf: number }> = ({ lf }) => {
  const parts = ["how", " do", " I", " use", " Cl", "aude", "?"];
  return (
    <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 12, width: 600 }}>
      {parts.map((p, i) => (
        <span
          key={i}
          style={{
            fontFamily: "Satoshi",
            fontWeight: 900,
            fontSize: 74,
            lineHeight: 1,
            padding: "14px 20px 16px",
            borderRadius: 16,
            whiteSpace: "pre",
            color: i % 2 ? INK : PAPER,
            background: i % 2 ? CLAY_LIGHT : CLAY,
            transform: `scale(${pop(lf, i * 2)})`,
          }}
        >
          {p.trim()}
        </span>
      ))}
    </div>
  );
};

const ContextWindow: React.FC<{ lf: number }> = ({ lf }) => {
  const cell = 66;
  const offset = -(lf * 3.4);
  const count = 18;
  const winW = cell * 5 + 8;
  return (
    <div style={{ position: "relative", width: 640, height: 150 }}>
      {Array.from({ length: count }, (_, i) => {
        const x = i * cell + offset + 40;
        const mid = x + cell / 2;
        const inside = mid > 320 - winW / 2 && mid < 320 + winW / 2;
        if (x < -10 || x > 610) return null;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: 44,
              width: 54,
              height: 62,
              borderRadius: 10,
              background: inside ? (i % 2 ? CLAY_LIGHT : CLAY) : "rgba(251,239,227,0.14)",
            }}
          />
        );
      })}
      <svg width={640} height={150} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <path
          d={`M ${320 - winW / 2 + 34} 14 H ${320 - winW / 2 + 12} Q ${320 - winW / 2} 14 ${320 - winW / 2} 26 V 124 Q ${320 - winW / 2} 136 ${320 - winW / 2 + 12} 136 H ${320 - winW / 2 + 34} M ${320 + winW / 2 - 34} 14 H ${320 + winW / 2 - 12} Q ${320 + winW / 2} 14 ${320 + winW / 2} 26 V 124 Q ${320 + winW / 2} 136 ${320 + winW / 2 - 12} 136 H ${320 + winW / 2 - 34}`}
          fill="none"
          stroke={PAPER}
          strokeWidth={9}
          strokeLinecap="round"
        />
      </svg>
    </div>
  );
};

const Mcp: React.FC<{ lf: number; icons: Icons }> = ({ lf, icons }) => {
  const tools = [
    { d: icons.github, x: -220, y: -78 },
    { d: icons.drive, x: 220, y: -78 },
    { d: icons.notion, x: -220, y: 78 },
    { d: icons.gmail, x: 220, y: 78 },
  ];
  return (
    <div style={{ position: "relative", width: 560, height: 260 }}>
      <svg width={560} height={260} style={{ position: "absolute", overflow: "visible" }}>
        {tools.map((t, i) => {
          const p = interpolate(lf, [i * 2, i * 2 + 9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const pulse = ((lf + i * 9) % 26) / 26;
          return (
            <g key={i}>
              <line
                x1={280}
                y1={130}
                x2={280 + t.x * p}
                y2={130 + t.y * p}
                stroke={CLAY}
                strokeWidth={8}
                strokeLinecap="round"
              />
              {p === 1 && <circle cx={280 + t.x * pulse} cy={130 + t.y * pulse} r={10} fill={PAPER} />}
            </g>
          );
        })}
      </svg>
      <Spark d={icons.claude} size={124} x={280} y={130} />
      {tools.map((t, i) => (
        <div key={i} style={{ position: "absolute", left: 0, top: 0, transform: `scale(${pop(lf, 5 + i * 2)})`, transformOrigin: `${280 + t.x}px ${130 + t.y}px` }}>
          <Spark d={t.d} size={82} color={PAPER} x={280 + t.x} y={130 + t.y} />
        </div>
      ))}
    </div>
  );
};

const Multi: React.FC<{ lf: number; icons: Icons }> = ({ lf, icons }) => {
  const s = spring({ frame: lf, fps, config: { damping: 13, stiffness: 150, mass: 0.6 } });
  return (
    <div style={{ position: "relative", width: 560, height: 240 }}>
      {[-190, 0, 190].map((dx, i) => (
        <Spark key={i} d={icons.claude} size={150} color={i === 1 ? CLAY : CLAY_LIGHT} x={280 + dx * s} y={120} rotate={lf * (i === 1 ? 1.4 : -1.4)} />
      ))}
    </div>
  );
};

const Orchestration: React.FC<{ lf: number; icons: Icons }> = ({ lf, icons }) => {
  const xs = [90, 280, 470];
  const active = Math.floor(lf / 9) % 3;
  return (
    <div style={{ position: "relative", width: 560, height: 260 }}>
      <svg width={560} height={260} style={{ position: "absolute", overflow: "visible" }}>
        {xs.map((x, i) => (
          <path
            key={i}
            d={`M 280 70 C 280 130 ${x} 110 ${x} 190`}
            fill="none"
            stroke={i === active ? PAPER : CLAY}
            strokeWidth={8}
            strokeLinecap="round"
          />
        ))}
      </svg>
      <Spark d={icons.claude} size={124} x={280} y={50} color={PAPER} />
      {xs.map((x, i) => (
        <Spark key={i} d={icons.claude} size={i === active ? 100 : 82} x={x} y={208} color={i === active ? CLAY_LIGHT : CLAY} />
      ))}
    </div>
  );
};

const AgentLoop: React.FC<{ lf: number; icons: Icons }> = ({ lf, icons }) => {
  const r = 104;
  const steps = [
    { t: "plan", a: -90 },
    { t: "act", a: 30 },
    { t: "check", a: 150 },
  ];
  const head = (lf * 8 - 90) % 360;
  const active = Math.floor(((head + 90 + 360) % 360) / 120);
  const tip = (head * Math.PI) / 180;
  return (
    <div style={{ position: "relative", width: 560, height: 280 }}>
      <svg width={560} height={280} style={{ position: "absolute", overflow: "visible" }}>
        <circle cx={280} cy={146} r={r} fill="none" stroke={CLAY} strokeWidth={9} />
        <circle cx={280 + Math.cos(tip) * r} cy={146 + Math.sin(tip) * r} r={17} fill={PAPER} />
      </svg>
      <Spark d={icons.claude} size={96} x={280} y={146} />
      {steps.map((s, i) => {
        const a = (s.a * Math.PI) / 180;
        return (
          <div
            key={s.t}
            style={{
              position: "absolute",
              left: 280 + Math.cos(a) * (r + (i === 0 ? 0 : 92)) - 90,
              top: 146 + Math.sin(a) * (r + (i === 0 ? 42 : 34)) - 26,
              width: 180,
              textAlign: "center",
              fontFamily: "Satoshi",
              fontWeight: 900,
              fontSize: 42,
              color: i === active ? PAPER : CLAY_LIGHT,
            }}
          >
            {s.t}
          </div>
        );
      })}
    </div>
  );
};

export const RouteMap: React.FC<{ icons: Icons; from: number; to: number }> = ({ icons, from, to }) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  const cam = camera(f);
  const leave = interpolate(f, [to - 9, to], [0, -1200], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.in(Easing.cubic),
  });
  const enter = spring({ frame: f - from, fps, config: { damping: 16, stiffness: 150, mass: 0.7 } });
  const tip = point(cam.len);
  const tailP = interpolate(f, [at.everything + 20, at.discover + 22], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const tailStart = point(lengths.s5);
  const tailEnd = tailStart.x - 560;
  const mainPath = `M ${LEFT} ${TRAIL_Y} H ${SPACING * 2} A ${RADIUS} ${RADIUS} 0 0 1 ${SPACING * 2} ${TRAIL_Y + ROW} H 0`;
  const qs = pop(f - (at.everything + 22));
  const lf = (lit: number) => f - lit;
  const stationContent = (i: number) => {
    const l = Math.max(lf(STOPS[i].lit), 0);
    if (i === 0) return <Tokens lf={l} />;
    if (i === 1) return <ContextWindow lf={l} />;
    if (i === 2) return <Mcp lf={l} icons={icons} />;
    if (i === 3) return <Multi lf={l} icons={icons} />;
    if (i === 4) return <Orchestration lf={l} icons={icons} />;
    return <AgentLoop lf={l} icons={icons} />;
  };
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        top: 0,
        transformOrigin: "0 0",
        transform: `translate(${540 - cam.x * cam.s}px, ${interpolate(enter, [0, 1], [700, 450]) + leave - cam.y * cam.s}px) scale(${cam.s})`,
      }}
    >
      <svg width={10} height={10} style={{ position: "absolute", overflow: "visible" }}>
        <path
          d={mainPath}
          fill="none"
          stroke={PAPER}
          strokeOpacity={0.14}
          strokeWidth={14}
          strokeLinecap="round"
          pathLength={lengths.s5}
          strokeDasharray={`${cam.len + 760} ${lengths.s5}`}
        />
        <path
          d={mainPath}
          fill="none"
          stroke={CLAY}
          strokeWidth={14}
          strokeLinecap="round"
          pathLength={lengths.s5}
          strokeDasharray={`${cam.len} ${lengths.s5}`}
        />
        <path
          d={`M 0 ${TRAIL_Y + ROW} H ${tailStart.x + (tailEnd - tailStart.x) * tailP}`}
          fill="none"
          stroke={CLAY_LIGHT}
          strokeWidth={14}
          strokeLinecap="round"
          strokeDasharray="4 34"
        />
        {STOPS.filter((s) => f >= s.lit || s.y === cam.y).map((s) => (
          <circle key={s.label} cx={s.x} cy={s.y + TRAIL_Y} r={24} fill={f >= s.lit ? CLAY : "#3A2A20"} stroke={INK} strokeWidth={8} />
        ))}
      </svg>

      {f < at.tokens && (
        <div
          style={{
            position: "absolute",
            left: -430,
            width: 860,
            top: -60,
            textAlign: "center",
            fontFamily: "Tanker",
            fontSize: 200,
            color: PAPER,
            letterSpacing: "0.015em",
            lineHeight: 1,
            whiteSpace: "nowrap",
          }}
        >
          THE BASICS
        </div>
      )}

      {STOPS.map((s, i) => {
        const lit = f >= s.lit;
        if (i === 0 && !lit) return null;
        return (
          <div
            key={s.label}
            style={{
              position: "absolute",
              left: s.x - 340,
              top: s.y - 215,
              width: 680,
              height: 380,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "flex-end",
              opacity: lit ? 1 : s.y === cam.y ? 0.22 : 0,
              transform: `scale(${lit ? interpolate(pop(lf(s.lit)), [0, 1], [0.9, 1]) : 0.9})`,
            }}
          >
            <div style={{ flex: 1, display: "flex", alignItems: "center", justifyContent: "center" }}>{stationContent(i)}</div>
            <div
              style={{
                fontFamily: "Tanker",
                fontSize: s.size,
                lineHeight: 1.06,
                letterSpacing: "0.02em",
                color: PAPER,
                whiteSpace: "nowrap",
              }}
            >
              {s.label}
            </div>
          </div>
        );
      })}

      {f >= at.rightUp && f < at.multi && (
        <div
          style={{
            position: "absolute",
            left: SPACING * 2 - 340,
            top: 240,
            width: 680,
            textAlign: "center",
            fontFamily: "Tanker",
            fontSize: 130,
            lineHeight: 1,
            color: CLAY_LIGHT,
            letterSpacing: "0.015em",
            whiteSpace: "nowrap",
          }}
        >
          RIGHT UP TO
        </div>
      )}

      {f >= at.everything + 22 && (
        <div
          style={{
            position: "absolute",
            left: tailEnd - 200,
            top: ROW - 190,
            width: 400,
            textAlign: "center",
            fontFamily: "Tanker",
            fontSize: 380,
            lineHeight: 1,
            color: CLAY_LIGHT,
            transform: `scale(${qs})`,
          }}
        >
          ?
        </div>
      )}

      <Spark d={icons.claude} size={86} x={tip.x} y={tip.y} color={PAPER} rotate={f * 3} />

      {STOPS.map((s) => (
        <Sequence key={s.label} from={s.lit} layout="none">
          <Audio src={staticFile("sfx/pop.wav")} volume={0.3} />
        </Sequence>
      ))}
    </div>
  );
};
