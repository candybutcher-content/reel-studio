import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
  getStaticFiles,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
} from "remotion";
import tl from "./reel5.json";
import { CLAY, CLAY_LIGHT, INK, PAPER, fps } from "./theme";

const body = "Satoshi";
const display = "Tanker";
const RED = "#FF3B30";
const W = (i: number) => Math.round(tl.words[i].s * fps);
const SEG = tl.segs.map((s) => s.from);
const END = tl.frames;

const pop = (f: number, at: number, stiffness = 220) =>
  spring({ frame: f - at, fps, config: { damping: 15, stiffness, mass: 0.6 } });
const typed = (f: number, at: number, text: string, cps = 24) =>
  text.slice(0, Math.max(0, Math.floor(((f - at) / fps) * cps)));
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

type Kind = "face" | "mix" | "full";
type Shot = { at: number; kind: Kind; g?: string };
const SHOTS: Shot[] = [
  { at: 0, kind: "face" },
  { at: W(7), kind: "mix", g: "swipe" },
  { at: SEG[1], kind: "face" },
  { at: W(29), kind: "full", g: "blocked" },
  { at: SEG[3], kind: "face" },
  { at: SEG[4], kind: "mix", g: "emu" },
  { at: W(49), kind: "full", g: "capture" },
  { at: SEG[5], kind: "face" },
  { at: W(59), kind: "mix", g: "tap" },
  { at: SEG[7], kind: "face" },
  { at: W(76), kind: "full", g: "map" },
  { at: SEG[9], kind: "mix", g: "scroll" },
  { at: W(95), kind: "face" },
  { at: SEG[10], kind: "full", g: "robot" },
  { at: W(106), kind: "face" },
  { at: SEG[12], kind: "full", g: "scan" },
  { at: W(137), kind: "mix", g: "type" },
  { at: SEG[13], kind: "face" },
  { at: W(152), kind: "mix", g: "prs" },
  { at: SEG[14], kind: "full", g: "repo" },
  { at: W(166), kind: "face" },
];
const shotAt = (f: number) => SHOTS.filter((s) => s.at <= f).pop() as Shot;
const shotEnd = (s: Shot) => SHOTS[SHOTS.indexOf(s) + 1]?.at ?? END;

const ZOOMS: [number, number][] = [
  [W(16), 0.16],
  [W(35), 0.2],
  [W(54), 0.24],
  [W(72), 0.12],
  [W(109), 0.06],
  [W(112), 0.12],
  [W(113), 0.18],
  [W(117), 0.24],
  [W(127), 0.2],
  [W(151), 0.16],
  [W(171), 0.1],
];
const segIdx = (f: number) => SEG.filter((s) => s <= f).length - 1;
const FRAMING = (i: number) => (i === 0 ? { s: 1.2, oy: 1300 } : i % 2 ? { s: 1.3, oy: 1450 } : { s: 1.6, oy: 930 });
const faceScale = (f: number) => {
  const i = segIdx(f);
  const base = FRAMING(i).s;
  const zs = ZOOMS.filter(([at]) => at <= f && segIdx(at) === i);
  if (!zs.length) return base;
  const [at, amt] = zs[zs.length - 1];
  const prev = zs.length > 1 ? zs[zs.length - 2][1] : 0;
  return base + prev + (amt - prev) * pop(f, at, 160);
};

const PROBLEMS = ["Screenshots blocked", "Where to tap", "Openers"];
const NAMED = [W(28), W(72), W(128)];
const TICKED = [W(54), W(96), W(145)];
const HUMAN = ["Finger sizes", "Pressures", "Curved swipes", "Reading pauses"];
const HUMAN_AT = [W(109), W(112), W(113), W(117)];
const BIGLIST = [SEG[1], W(29)];
const HUMANLIST = [W(106) - 4, SEG[11]];

const BIGWORDS: [string, number, number, string][] = [
  ["BLIND", W(36), SEG[4], RED],
  ["PERFECT!", W(54), W(59), CLAY],
  ["OPENERS", W(128), SEG[12], CLAY],
  ["V1", W(151), W(152), CLAY],
];

type Fx = [string, number, number];
const WHOOSHES = ["whoosh", "swish", "whoosh2", "whip", "whoosh3"];
const at0 = (g: string) => (SHOTS.find((s) => s.g === g) as Shot).at;
const keys = (from: number, frames: number, every = 3): Fx[] =>
  Array.from({ length: Math.floor(frames / every) }, (_, i) => ["key", from + i * every, 0.14] as Fx);
const ACCENTS: Fx[] = [
  ["boom", 0, 0.45],
  ...SHOTS.slice(1).filter((s) => s.kind !== "face").map((s, i) => [WHOOSHES[i % WHOOSHES.length], s.at - 4, 0.32] as Fx),
  ...SHOTS.slice(1).filter((s, i) => s.kind === "face" && SHOTS[i].kind !== "face").map((s) => ["swish", s.at - 2, 0.2] as Fx),
  ["glitch", W(36), 0.35],
  ["thud", W(36), 0.5],
  ["ding", W(54), 0.35],
  ["boom", W(54), 0.4],
  ["boom", W(128), 0.4],
  ["thud", W(151), 0.55],
  ...NAMED.flatMap((at, i) => keys(at, Math.round((PROBLEMS[i].length / 30) * fps))),
  ...TICKED.map((at) => ["ding", at, 0.3] as Fx),
  ...HUMAN_AT.map((at, i) => [`tap${(i % 4) + 1}`, at, 0.5] as Fx),
  ...HUMAN_AT.map((at) => ["pop", at, 0.35] as Fx),
  ["shutter", at0("blocked") + 7, 0.5],
  ["glitch", at0("blocked") + 12, 0.3],
  ["shutter", at0("capture") + 26, 0.5],
  ["glitch", at0("robot") + 58, 0.35],
  ["thud", at0("robot") + 58, 0.4],
  ...keys(at0("type") + 6, 60),
  ["rise", W(124), 0.3],
  ["click", W(171), 0.55],
  ["ding", W(171) + 12, 0.3],
];
const busy = (f: number) => ACCENTS.some(([, a]) => Math.abs(a - f) < 4);
const TAPS: Fx[] = tl.chunks
  .map((c) => Math.round(tl.words[c[0]].s * fps) - 1)
  .filter((f) => !busy(f))
  .map((f, i) => [`tap${(i % 4) + 1}`, f, 0.16] as Fx);
const SFX: Fx[] = [...ACCENTS, ...TAPS];

const speaking = (f: number) => tl.words.some((w) => f >= w.s * fps - 3 && f <= w.e * fps + 6);
const musicVolume = (f: number) =>
  interpolate(f, [0, 8, END - 25, END], [0, 1, 1, 0], clamp) * (speaking(f) ? 0.09 : 0.2);

const Face: React.FC = () => {
  const f = useCurrentFrame();
  const shot = shotAt(f);
  const i = segIdx(f);
  const fr = FRAMING(i);
  const cutAt = Math.max(SEG[i], shot.at);
  const settle = interpolate(f - cutAt, [0, 6], [1, 0], clamp);
  const s = faceScale(f) * (1 + 0.07 * settle);
  const blur = interpolate(f - cutAt, [0, 3], [7, 0], clamp);
  const shake = SFX.some(([n, a]) => (n === "boom" || n === "thud") && f >= a && f < a + 6) ? Math.sin(f * 2.7) * 9 : 0;
  const vid = (
    <AbsoluteFill
      style={{
        transform: `translate(${shake}px, ${shake * 0.6}px) scale(${shot.kind === "mix" ? 1.1 : s})`,
        transformOrigin: shot.kind === "mix" ? "540px 930px" : `540px ${fr.oy}px`,
        filter: blur > 0.2 ? `blur(${blur}px)` : undefined,
      }}
    >
      {tl.segs.map((g, i) => (
        <Sequence key={i} from={g.from} durationInFrames={g.frames} layout="none">
          <OffthreadVideo
            src={staticFile(`reel5/${g.src}.mp4`)}
            startFrom={Math.round(g.a * fps)}
            volume={(fr) => interpolate(fr, [0, 2, g.frames - 3, g.frames - 1], [0, 1, 1, 0], clamp)}
            style={{ width: 1080, height: 1920 }}
          />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
  if (shot.kind === "full") return <AbsoluteFill style={{ opacity: 0 }}>{vid}</AbsoluteFill>;
  if (shot.kind === "face") return vid;
  const e = pop(f, shot.at, 260);
  return (
    <div
      style={{
        position: "absolute",
        left: 200,
        top: 1320,
        width: 680,
        height: 540,
        borderRadius: 40,
        overflow: "hidden",
        boxShadow: "0 24px 60px rgba(0,0,0,0.55)",
        border: `6px solid ${CLAY}`,
        transform: `translateY(${interpolate(e, [0, 1], [80, 0])}px)`,
      }}
    >
      <div style={{ position: "absolute", left: -200, top: -660, width: 1080, height: 1920 }}>
        {vid}
      </div>
    </div>
  );
};

const Backdrop: React.FC = () => {
  const f = useCurrentFrame();
  if (shotAt(f).kind === "face") return null;
  return (
    <AbsoluteFill style={{ background: INK }}>
      <AbsoluteFill
        style={{ background: "radial-gradient(circle at 50% 42%, rgba(217,119,87,0.22), rgba(217,119,87,0) 60%)" }}
      />
      <AbsoluteFill style={{ backgroundImage: `url(${staticFile("grain.png")})`, opacity: 0.6 }} />
    </AbsoluteFill>
  );
};

const SEGMAP: Record<string, string> = {
  "0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc",
  "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg",
};
const Digit: React.FC<{ d: string }> = ({ d }) => {
  const on = SEGMAP[d];
  const seg = (k: string, x: number, y: number, w: number, h: number) => (
    <rect key={k} x={x} y={y} width={w} height={h} rx={3} fill={RED} opacity={on.includes(k) ? 1 : 0.1} />
  );
  return (
    <svg width={40} height={70} viewBox="0 0 40 70">
      {seg("a", 7, 0, 26, 6)}
      {seg("b", 34, 6, 6, 26)}
      {seg("c", 34, 38, 6, 26)}
      {seg("d", 7, 64, 26, 6)}
      {seg("e", 0, 38, 6, 26)}
      {seg("f", 0, 6, 6, 26)}
      {seg("g", 7, 32, 26, 6)}
    </svg>
  );
};

const Stopwatch: React.FC = () => {
  const f = useCurrentFrame();
  const t = Math.min(f, W(183)) / fps;
  const txt = `${String(Math.floor(t)).padStart(2, "0")}${String(Math.floor((t * 100) % 100)).padStart(2, "0")}`;
  const s = pop(f, 0, 300);
  return (
    <div
      style={{
        position: "absolute",
        right: 56,
        top: 232,
        display: "flex",
        alignItems: "center",
        gap: 8,
        background: "#0B0705",
        border: "3px solid #2A1D16",
        borderRadius: 14,
        padding: "12px 18px",
        filter: `drop-shadow(0 0 10px rgba(255,59,48,0.55))`,
        transform: `scale(${s})`,
        transformOrigin: "100% 0",
      }}
    >
      <Digit d={txt[0]} />
      <Digit d={txt[1]} />
      <div style={{ width: 8, height: 8, borderRadius: 4, background: RED, alignSelf: "flex-end", margin: "0 2px 2px" }} />
      <Digit d={txt[2]} />
      <Digit d={txt[3]} />
    </div>
  );
};

const shadow = "0 3px 14px rgba(0,0,0,0.75), 0 1px 3px rgba(0,0,0,0.9)";

const Row: React.FC<{ n: number; text: string; named: number; ticked: number; size: number }> = ({
  n,
  text,
  named,
  ticked,
  size,
}) => {
  const f = useCurrentFrame();
  const done = f >= ticked;
  const tk = pop(f, ticked, 300);
  const shown = f >= named ? typed(f, named, text, 30) : "";
  return (
    <div
      style={{
        fontFamily: body,
        fontWeight: 900,
        fontSize: size,
        lineHeight: 1.35,
        color: done ? PAPER : f >= named ? CLAY_LIGHT : "rgba(251,239,227,0.55)",
        whiteSpace: "nowrap",
        textShadow: shadow,
      }}
    >
      {n}. {shown || (f < named ? "_ _ _ _ _" : "")}
      {done ? (
        <span style={{ color: CLAY, marginLeft: 12, display: "inline-block", transform: `scale(${tk})` }}>✓</span>
      ) : null}
    </div>
  );
};

const Hud: React.FC = () => {
  const f = useCurrentFrame();
  const t0 = pop(f, 0, 300);
  const big = f >= BIGLIST[0] && f < BIGLIST[1];
  const human = f >= HUMANLIST[0] && f < HUMANLIST[1];
  const intoBig = pop(f, BIGLIST[0], 180);
  const outBig = pop(f, BIGLIST[1], 180);
  const k = f < BIGLIST[1] ? intoBig : 1 - outBig;
  const listX = interpolate(k, [0, 1], [56, 70]);
  const listY = interpolate(k, [0, 1], [340, 400]);
  const listS = interpolate(k, [0, 1], [1, 2.3]);
  const covered = BIGWORDS.some(([, at, to]) => f >= at && f < to) || f >= W(171);
  const showList = f >= BIGLIST[0] && !human && !covered;
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: 56,
          top: 232,
          fontFamily: display,
          fontSize: 66,
          lineHeight: 1,
          color: PAPER,
          letterSpacing: "0.02em",
          textShadow: shadow,
          opacity: t0,
          transform: `translateX(${interpolate(t0, [0, 1], [-40, 0])}px)`,
        }}
      >
        I AUTOMATED HINGE
        <div style={{ fontFamily: body, fontWeight: 700, fontSize: 30, letterSpacing: 0, marginTop: 4, opacity: 0.9 }}>
          (3 problems, 1 minute)
        </div>
      </div>
      {showList ? (
        <div
          style={{
            position: "absolute",
            left: listX,
            top: listY,
            transform: `scale(${listS})`,
            transformOrigin: "0 0",
            padding: big ? "10px 22px" : 0,
            background: big ? `rgba(23,16,11,${0.55 * k})` : "transparent",
            borderRadius: 16,
          }}
        >
          {PROBLEMS.map((p, i) => (
            <Row key={p} n={i + 1} text={p} named={NAMED[i]} ticked={TICKED[i]} size={34} />
          ))}
        </div>
      ) : null}
      {human ? <HumanList /> : null}
    </>
  );
};

const HumanList: React.FC = () => {
  const f = useCurrentFrame();
  const e = pop(f, HUMANLIST[0], 200);
  return (
    <div
      style={{
        position: "absolute",
        left: 90,
        right: 90,
        top: 360,
        padding: "22px 36px 26px",
        background: "rgba(23,16,11,0.62)",
        borderRadius: 26,
        border: `4px solid ${CLAY}`,
        opacity: e,
        transform: `translateY(${interpolate(e, [0, 1], [-30, 0])}px)`,
      }}
    >
      <div style={{ fontFamily: display, fontSize: 64, color: CLAY, letterSpacing: "0.03em", lineHeight: 1.1 }}>
        LOOK HUMAN
      </div>
      {HUMAN.map((h, i) => {
        const on = f >= HUMAN_AT[i];
        const s = pop(f, HUMAN_AT[i], 320);
        return (
          <div
            key={h}
            style={{
              fontFamily: body,
              fontWeight: 900,
              fontSize: 58,
              lineHeight: 1.3,
              color: on ? PAPER : "rgba(251,239,227,0.3)",
              display: "flex",
              alignItems: "center",
              gap: 20,
            }}
          >
            <span
              style={{
                width: 50,
                height: 50,
                borderRadius: 10,
                border: `5px solid ${on ? CLAY : "rgba(251,239,227,0.3)"}`,
                background: on ? CLAY : "transparent",
                color: INK,
                fontSize: 40,
                display: "grid",
                placeContent: "center",
                transform: `scale(${on ? interpolate(s, [0, 1], [1.5, 1]) : 1})`,
                flex: "none",
              }}
            >
              {on ? "✓" : ""}
            </span>
            {h}
          </div>
        );
      })}
    </div>
  );
};

const BigWord: React.FC = () => {
  const f = useCurrentFrame();
  const b = BIGWORDS.find(([, at, to]) => f >= at && f < to);
  if (!b) return null;
  const [text, at, , color] = b;
  const s = pop(f, at, 260);
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        top: 420,
        textAlign: "center",
        fontFamily: display,
        fontSize: text.length > 5 ? 230 : 300,
        lineHeight: 1,
        color,
        letterSpacing: "0.02em",
        WebkitTextStroke: `6px ${INK}`,
        paintOrder: "stroke fill",
        textShadow: "0 18px 40px rgba(0,0,0,0.6)",
        transform: `scale(${interpolate(s, [0, 1], [1.8, 1])}) rotate(${interpolate(s, [0, 1], [-8, -3])}deg)`,
        opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
      }}
    >
      {text}
    </div>
  );
};

const Captions: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / fps;
  const { words, chunks } = tl;
  const idx = chunks.findIndex((c, i) => t >= words[c[0]].s - 0.05 && (i === chunks.length - 1 || t < words[chunks[i + 1][0]].s - 0.05));
  if (idx < 0) return null;
  const c = chunks[idx];
  const kind = shotAt(f).kind;
  const top = kind === "full" ? 1500 : kind === "mix" ? 1215 : 1290;
  const s = pop(f, Math.round(words[c[0]].s * fps) - 2, 340);
  return (
    <div
      style={{
        position: "absolute",
        top,
        left: 48,
        right: 48,
        textAlign: "center",
        transform: `scale(${interpolate(s, [0, 1], [0.85, 1])})`,
      }}
    >
      <span
        style={{
          display: "inline-block",
          background: INK,
          color: PAPER,
          fontFamily: body,
          fontWeight: 900,
          fontSize: 66,
          lineHeight: 1.1,
          padding: "10px 24px 14px",
          borderRadius: 14,
        }}
      >
        {c.map((wi, i) => {
          const w = words[wi];
          const active = t >= w.s && (i === c.length - 1 || t < words[c[i + 1]].s);
          return (
            <span key={wi} style={{ color: active ? CLAY : PAPER }}>
              {w.w.replace(/[,.]$/, "")}
              {i < c.length - 1 ? " " : ""}
            </span>
          );
        })}
      </span>
    </div>
  );
};

const PhoneShell: React.FC<{ w?: number; h?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({
  w = 330,
  h = 600,
  children,
  style,
}) => (
  <div
    style={{
      position: "relative",
      width: w,
      height: h,
      flex: "none",
      borderRadius: 44,
      border: "10px solid #3A2A20",
      background: "#FBF4EA",
      overflow: "hidden",
      color: "#2B211A",
      boxShadow: "0 30px 60px rgba(0,0,0,0.5)",
      ...style,
    }}
  >
    {children}
  </div>
);

const Pic: React.FC<{ h?: number; hue?: number }> = ({ h = 320, hue = 0 }) => (
  <div
    style={{
      height: h,
      position: "relative",
      overflow: "hidden",
      background: "linear-gradient(170deg,#F6C99B,#D98C6A 55%,#7B5A49)",
      filter: `hue-rotate(${hue}deg)`,
    }}
  >
    <div style={{ position: "absolute", left: 200, top: 50, width: 76, height: 76, borderRadius: "50%", background: "#FFF3D6" }} />
    <div style={{ position: "absolute", left: -40, right: -40, bottom: -90, height: 190, borderRadius: "50%", background: "#5B4134" }} />
  </div>
);

const Prompt: React.FC<{ q?: string; a?: string }> = ({ q = "My simple pleasure", a = "Sunday chai and a crossword" }) => (
  <div style={{ margin: 14, background: "#fff", borderRadius: 18, padding: 16, fontFamily: body, fontWeight: 900, fontSize: 28, lineHeight: 1.2 }}>
    <div style={{ fontWeight: 700, fontSize: 19, color: "#8A7565" }}>{q}</div>
    {a}
  </div>
);

const Btn: React.FC<{ like?: boolean; style?: React.CSSProperties }> = ({ like, style }) => (
  <div
    style={{
      position: "absolute",
      width: 68,
      height: 68,
      borderRadius: "50%",
      background: "#fff",
      display: "grid",
      placeContent: "center",
      fontSize: 34,
      color: like ? CLAY : "#555",
      boxShadow: "0 4px 12px rgba(0,0,0,0.2)",
      ...style,
    }}
  >
    {like ? "♥" : "✕"}
  </div>
);

const Profile: React.FC<{ hue?: number }> = ({ hue }) => (
  <>
    <Pic hue={hue} />
    <Prompt />
    <Btn like style={{ right: 16, top: 236 }} />
    <Btn style={{ left: 16, bottom: 18 }} />
  </>
);

const Window: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => (
  <div style={{ border: "5px solid #6D6D6D", borderRadius: 18, overflow: "hidden", background: "#1F1F1F", boxShadow: "0 30px 70px rgba(0,0,0,0.6)" }}>
    <div style={{ display: "flex", justifyContent: "space-between", gap: 40, background: "#2D2D2D", color: "#DDD", fontFamily: body, fontWeight: 700, fontSize: 26, padding: "12px 20px" }}>
      <span>{title}</span>
      <span style={{ letterSpacing: "0.3em" }}>— ☐ ✕</span>
    </div>
    <div style={{ padding: "26px 70px 34px", position: "relative" }}>{children}</div>
  </div>
);

const Label: React.FC<{ children: React.ReactNode; color?: string; style?: React.CSSProperties }> = ({ children, color = CLAY, style }) => (
  <div style={{ fontFamily: display, fontSize: 84, color, letterSpacing: "0.03em", lineHeight: 1, textAlign: "center", ...style }}>
    {children}
  </div>
);

const Stage: React.FC<{ children: React.ReactNode; col?: boolean }> = ({ children, col }) => (
  <div style={{ position: "relative", width: "100%", height: "100%", display: "flex", flexDirection: col ? "column" : "row", alignItems: "center", justifyContent: "center", gap: 36 }}>
    {children}
  </div>
);

const G: Record<string, React.FC<{ f: number; d: number }>> = {
  swipe: ({ f }) => {
    const cycle = 26;
    const n = Math.floor(f / cycle);
    const p = (f % cycle) / cycle;
    const x = interpolate(p, [0.45, 0.8], [0, n % 3 === 1 ? -520 : 520], clamp);
    const liked = n - Math.floor((n + 1) / 3) + (p > 0.6 && n % 3 !== 1 ? 1 : 0);
    return (
      <Stage col>
        <Window title="Android Emulator · Hinge">
          <div style={{ position: "relative", width: 330, height: 600 }}>
            <PhoneShell style={{ position: "absolute" }}>
              <Profile hue={(n + 1) * 40} />
            </PhoneShell>
            <PhoneShell style={{ position: "absolute", transform: `translateX(${x}px) rotate(${x / 30}deg)` }}>
              <Profile hue={n * 40} />
            </PhoneShell>
          </div>
        </Window>
        <div style={{ fontFamily: body, fontWeight: 900, fontSize: 46, color: PAPER }}>
          bot liked <span style={{ color: CLAY }}>{Math.max(0, liked)}</span> · no hands
        </div>
      </Stage>
    );
  },
  blocked: ({ f }) => {
    const flash = interpolate(f, [6, 9, 16], [0, 1, 0], clamp);
    const black = f > 9;
    const t = pop(f, 14, 260);
    return (
      <Stage col>
        <PhoneShell w={400} h={720} style={{ background: black ? "#000" : "#FBF4EA" }}>
          {black ? null : <Profile />}
          <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
          {black ? (
            <div
              style={{
                position: "absolute",
                left: 24,
                right: 24,
                bottom: 70,
                background: "#3A3A3A",
                color: "#fff",
                borderRadius: 34,
                padding: "18px 22px",
                fontFamily: body,
                fontWeight: 700,
                fontSize: 27,
                lineHeight: 1.25,
                textAlign: "center",
                opacity: t,
                transform: `translateY(${interpolate(t, [0, 1], [30, 0])}px)`,
              }}
            >
              Can't take screenshot due to security policy
            </div>
          ) : null}
        </PhoneShell>
        <Label color={RED}>SCREENSHOT BLOCKED</Label>
      </Stage>
    );
  },
  emu: ({ f }) => {
    const s = pop(f, 0, 160);
    const drop = pop(f, 10, 200);
    return (
      <Stage col>
        <div style={{ transform: `scale(${interpolate(s, [0, 1], [0.8, 1])})`, opacity: s }}>
          <Window title="Android Emulator - Pixel API 35">
            <div style={{ width: 330, height: 600, transform: `translateY(${interpolate(drop, [0, 1], [-700, 0])}px)` }}>
              <PhoneShell>
                <Profile />
              </PhoneShell>
            </div>
          </Window>
        </div>
      </Stage>
    );
  },
  capture: ({ f }) => {
    const sweep = interpolate(f, [4, 26], [0, 1], clamp);
    const click = interpolate(f, [26, 29, 36], [0, 1, 0], clamp);
    const fly = pop(f, 30, 160);
    return (
      <Stage col>
        <div style={{ position: "relative" }}>
          <Window title="Android Emulator">
            <PhoneShell>
              <Profile />
            </PhoneShell>
            <div
              style={{
                position: "absolute",
                left: 30,
                top: 14,
                width: `calc((100% - 60px) * ${sweep})`,
                height: `calc((100% - 28px) * ${sweep})`,
                border: `7px dashed ${CLAY}`,
                background: "rgba(217,119,87,0.14)",
              }}
            />
            <AbsoluteFill style={{ background: "#fff", opacity: click * 0.8 }} />
          </Window>
          {f >= 30 ? (
            <div
              style={{
                position: "absolute",
                right: interpolate(fly, [0, 1], [180, -60]),
                bottom: interpolate(fly, [0, 1], [300, -40]),
                background: PAPER,
                color: INK,
                fontFamily: body,
                fontWeight: 900,
                fontSize: 34,
                padding: "16px 22px",
                borderRadius: 14,
                transform: `rotate(${interpolate(fly, [0, 1], [0, 5])}deg) scale(${interpolate(fly, [0, 1], [0.5, 1])})`,
                boxShadow: "0 12px 30px rgba(0,0,0,0.6)",
              }}
            >
              🖼 frame_0412.png
            </div>
          ) : null}
        </div>
        <Label style={{ fontSize: 64 }}>CAPTURE THE WINDOW</Label>
      </Stage>
    );
  },
  tap: ({ f }) => {
    const wob = Math.sin(f / 5) * 40;
    return (
      <Stage>
        <PhoneShell w={300} h={500}>
          <Profile />
        </PhoneShell>
        {[0, 1, 2].map((i) => {
          const s = pop(f, 4 + i * 6, 300);
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: [250, 640, 560][i],
                top: [40, 140, 380][i],
                fontFamily: display,
                fontSize: 120,
                color: CLAY,
                transform: `scale(${s}) rotate(${(i - 1) * 12}deg)`,
              }}
            >
              ?
            </div>
          );
        })}
        <div style={{ position: "absolute", left: 470 + wob, top: 260 + wob / 2, fontSize: 120, transform: "rotate(-12deg)" }}>👆</div>
      </Stage>
    );
  },
  map: ({ f }) => {
    const boxes: [string, React.CSSProperties][] = [
      ["photo", { left: 8, top: 8, width: 302, height: 306 }],
      ["prompt", { left: 8, top: 322, width: 302, height: 120 }],
      ["like", { right: 8, top: 228, width: 84, height: 84 }],
      ["skip", { left: 8, bottom: 10, width: 84, height: 84 }],
    ];
    const lines = interpolate(f, [34, 56], [0, 1], clamp);
    return (
      <Stage col>
        <div style={{ transform: "scale(1.3)", marginTop: 60 }}>
          <PhoneShell>
            <Profile />
            {boxes.map(([name, st], i) => {
              const s = pop(f, 6 + i * 7, 320);
              return (
                <div
                  key={name}
                  style={{
                    position: "absolute",
                    border: `5px dashed ${CLAY}`,
                    borderRadius: 12,
                    background: "rgba(217,119,87,0.2)",
                    fontFamily: body,
                    fontWeight: 900,
                    fontSize: 20,
                    color: "#fff",
                    padding: "2px 8px",
                    opacity: s,
                    transform: `scale(${interpolate(s, [0, 1], [1.3, 1])})`,
                    ...st,
                  }}
                >
                  <span style={{ background: CLAY, borderRadius: 6, padding: "0 6px" }}>{name}</span>
                </div>
              );
            })}
            <svg style={{ position: "absolute", inset: 0 }} width={310} height={580} viewBox="0 0 310 580">
              <path d="M268 312 L50 528" stroke={PAPER} strokeWidth={5} strokeDasharray="10 8" pathLength={1} strokeDashoffset={0} opacity={lines} />
              <path d="M160 160 L268 270" stroke={PAPER} strokeWidth={5} strokeDasharray="10 8" opacity={lines} />
            </svg>
            <div style={{ position: "absolute", left: 120, top: 420, background: INK, color: PAPER, fontFamily: body, fontWeight: 900, fontSize: 22, padding: "4px 10px", borderRadius: 8, opacity: lines }}>
              Δ 218, 216
            </div>
          </PhoneShell>
        </div>
        <Label style={{ fontSize: 60, marginTop: 70 }}>EVERY BUTTON, MAPPED</Label>
      </Stage>
    );
  },
  scroll: ({ f, d }) => {
    const y = interpolate(f, [0, d], [0, -360], clamp);
    const found = f > d * 0.55;
    const fs = pop(f, Math.round(d * 0.55), 300);
    return (
      <Stage>
        <PhoneShell>
          <div style={{ transform: `translateY(${y}px)` }}>
            <Pic />
            <Prompt />
            <Pic h={260} hue={60} />
            <Prompt q="I go crazy for" a="Late night maggi runs" />
          </div>
          <div
            style={{
              position: "absolute",
              right: 12,
              top: 232 + y < 120 ? 120 : 232 + y,
              width: 80,
              height: 80,
              borderRadius: "50%",
              background: "#fff",
              display: "grid",
              placeContent: "center",
              fontSize: 36,
              color: CLAY,
              outline: found ? `6px solid ${CLAY}` : "none",
              outlineOffset: 6,
            }}
          >
            ♥
          </div>
        </PhoneShell>
        {found ? (
          <div style={{ fontFamily: display, fontSize: 90, color: CLAY, transform: `scale(${fs}) rotate(-4deg)` }}>
            FOUND IT
            <div style={{ fontFamily: body, fontWeight: 900, fontSize: 36, color: PAPER }}>even mid-scroll</div>
          </div>
        ) : null}
      </Stage>
    );
  },
  robot: ({ f }) => {
    const n = Math.min(5, Math.floor(f / 10) + 1);
    const flag = pop(f, 58, 260);
    return (
      <Stage col>
        <div style={{ position: "relative", width: 760, height: 520, background: "#FBF4EA", borderRadius: 28, overflow: "hidden" }}>
          {Array.from({ length: n }).map((_, i) => (
            <div key={i} style={{ position: "absolute", left: 340, top: 40 + i * 92, width: 80, height: 80, borderRadius: "50%", background: "#8A8A8A" }} />
          ))}
          <div style={{ position: "absolute", left: 470, top: 40, fontFamily: body, fontWeight: 900, fontSize: 34, color: "#6D6158", lineHeight: 2.7 }}>
            {Array.from({ length: n }).map((_, i) => (
              <div key={i}>pressure 1.00</div>
            ))}
          </div>
          {f >= 58 ? (
            <div
              style={{
                position: "absolute",
                left: 60,
                top: 170,
                fontFamily: display,
                fontSize: 120,
                color: RED,
                border: `12px solid ${RED}`,
                borderRadius: 20,
                padding: "8px 26px 0",
                background: "rgba(23,16,11,0.85)",
                transform: `rotate(-10deg) scale(${interpolate(flag, [0, 1], [1.8, 1])})`,
              }}
            >
              FLAGGED
            </div>
          ) : null}
        </div>
        <Label style={{ fontSize: 64 }}>ROBOTS REPEAT</Label>
      </Stage>
    );
  },
  scan: ({ f }) => {
    const y = interpolate(f, [0, 40], [0, 560], { extrapolateRight: "clamp" });
    const tags = ["sunset hike", "chai lover", "crosswords"];
    return (
      <Stage>
        <PhoneShell>
          <Profile />
          <div style={{ position: "absolute", left: 0, right: 0, top: y, height: 16, background: CLAY, boxShadow: `0 0 40px 14px rgba(217,119,87,0.7)` }} />
        </PhoneShell>
        <div style={{ display: "grid", gap: 20 }}>
          <div style={{ fontFamily: display, fontSize: 60, color: PAPER }}>VISION MODEL</div>
          {tags.map((t, i) => {
            const s = pop(f, 10 + i * 9, 300);
            return (
              <span
                key={t}
                style={{
                  justifySelf: "start",
                  background: CLAY,
                  color: INK,
                  fontFamily: body,
                  fontWeight: 900,
                  fontSize: 42,
                  padding: "10px 26px",
                  borderRadius: 40,
                  transform: `scale(${s})`,
                  transformOrigin: "0 50%",
                }}
              >
                {t}
              </span>
            );
          })}
        </div>
      </Stage>
    );
  },
  type: ({ f }) => {
    const line = "okay the sunset hike photo is unreal. where was this??";
    return (
      <Stage col>
        <div style={{ display: "flex", gap: 30, alignItems: "center" }}>
          <div style={{ fontFamily: body, fontWeight: 900, fontSize: 70, color: "#9B8A7B", background: "#2A1D16", borderRadius: 30, padding: "14px 34px", textDecoration: `line-through ${RED} 8px` }}>
            Hey
          </div>
          <div style={{ fontFamily: display, fontSize: 70, color: CLAY }}>➜</div>
        </div>
        <div
          style={{
            maxWidth: 860,
            minHeight: 210,
            background: PAPER,
            color: INK,
            borderRadius: "40px 40px 40px 10px",
            padding: "26px 40px",
            fontFamily: body,
            fontWeight: 900,
            fontSize: 54,
            lineHeight: 1.22,
          }}
        >
          {typed(f, 6, line, 22)}
          <span style={{ display: "inline-block", width: "0.5em", height: "0.95em", background: CLAY, verticalAlign: "-0.1em", marginLeft: 6, opacity: Math.floor(f / 8) % 2 ? 0.3 : 1 }} />
        </div>
      </Stage>
    );
  },
  prs: ({ f }) => {
    const rows = ["+ swipe filters", "+ better openers", "+ your idea"];
    return (
      <Stage col>
        <RepoCard f={f} small />
        <div style={{ display: "grid", gap: 14, width: 820 }}>
          {rows.map((r, i) => {
            const s = pop(f, 8 + i * 8, 300);
            return (
              <div key={r} style={{ fontFamily: body, fontWeight: 900, fontSize: 44, color: i === 2 ? CLAY : PAPER, border: `4px dashed ${i === 2 ? CLAY : "#5A4636"}`, borderRadius: 18, padding: "12px 26px", opacity: s, transform: `translateX(${interpolate(s, [0, 1], [60, 0])}px)` }}>
                {r}
              </div>
            );
          })}
        </div>
      </Stage>
    );
  },
  repo: ({ f }) => (
    <Stage col>
      <RepoCard f={f} />
      <div style={{ fontFamily: body, fontWeight: 900, fontSize: 40, color: PAPER, background: "#2A1D16", borderRadius: 18, padding: "16px 26px", opacity: pop(f, 14, 240) }}>
        github.com/CandyButcher27/<span style={{ color: CLAY }}>hinge-automation</span>
      </div>
      <Label style={{ fontSize: 72 }}>OPEN SOURCE · FREE</Label>
    </Stage>
  ),
};

const RepoCard: React.FC<{ f: number; small?: boolean }> = ({ f, small }) => {
  const s = pop(f, 0, 180);
  return (
    <div
      style={{
        width: 900,
        background: "#0D1117",
        border: "3px solid #30363D",
        borderRadius: 22,
        padding: small ? 28 : 38,
        color: "#E6EDF3",
        fontFamily: body,
        transform: `translateY(${interpolate(s, [0, 1], [120, 0])}px) scale(${small ? 0.9 : 1})`,
        opacity: s,
      }}
    >
      <div style={{ fontWeight: 700, fontSize: 44, color: "#9198A1" }}>
        CandyButcher27 / <b style={{ color: "#4493F8" }}>hinge-automation</b>
      </div>
      <div style={{ fontWeight: 700, fontSize: 30, marginTop: 12, color: "#C9D1D9" }}>Cause who's got the time to swipe all day :))</div>
      <div style={{ display: "flex", gap: 16, marginTop: 22 }}>
        {["Public", "MIT", "Python", "V1"].map((t) => (
          <span key={t} style={{ border: "3px solid #30363D", borderRadius: 30, padding: "6px 22px", fontWeight: 700, fontSize: 28, color: t === "V1" ? CLAY : "#E6EDF3" }}>
            {t}
          </span>
        ))}
      </div>
    </div>
  );
};

const Graphic: React.FC = () => {
  const f = useCurrentFrame();
  const shot = shotAt(f);
  if (!shot.g) return null;
  const Comp = G[shot.g];
  const lf = f - shot.at;
  const d = shotEnd(shot) - shot.at;
  const e = pop(f, shot.at, 240);
  const dir = SHOTS.indexOf(shot) % 2 ? 1 : -1;
  const blur = interpolate(f - shot.at, [0, 6], [18, 0], clamp);
  const area = shot.kind === "mix" ? { top: 490, height: 720 } : { top: 500, height: 980 };
  return (
    <div
      style={{
        position: "absolute",
        left: 40,
        right: 40,
        ...area,
        transform: `translateX(${interpolate(e, [0, 1], [140 * dir, 0])}px) scale(${interpolate(e, [0, 1], [1.12, 1])})`,
        opacity: interpolate(e, [0, 0.3], [0, 1], clamp),
        filter: blur > 0.3 ? `blur(${blur}px)` : undefined,
      }}
    >
      <div style={{ position: "absolute", inset: 0, transform: shot.kind === "mix" ? "scale(0.98)" : "scale(1.18)" }}>
        <Comp f={lf} d={d} />
      </div>
    </div>
  );
};

const Arrow: React.FC = () => {
  const f = useCurrentFrame();
  if (f < W(166) || f >= SEG[15]) return null;
  const b = Math.abs(Math.sin((f - W(166)) / 5)) * 30;
  return (
    <svg style={{ position: "absolute", left: 440, top: 1430 + b }} width={200} height={240} viewBox="0 0 200 240">
      <path d="M70 10 H130 V130 H190 L100 230 L10 130 H70 Z" fill={CLAY} stroke={INK} strokeWidth={10} strokeLinejoin="round" />
    </svg>
  );
};

const Follow: React.FC = () => {
  const f = useCurrentFrame();
  if (f < W(171)) return null;
  const s = pop(f, W(171), 260);
  const on = f >= W(171) + 12;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 470, textAlign: "center", transform: `scale(${s})` }}>
      <span
        style={{
          display: "inline-block",
          fontFamily: body,
          fontWeight: 900,
          fontSize: 96,
          padding: "22px 70px 28px",
          borderRadius: 30,
          background: on ? "#2A1D16" : CLAY,
          color: PAPER,
          boxShadow: "0 18px 40px rgba(0,0,0,0.5)",
        }}
      >
        {on ? "Following ✓" : "Follow"}
      </span>
    </div>
  );
};

export const Reel5: React.FC = () => (
  <AbsoluteFill style={{ background: INK, overflow: "hidden" }}>
    <Backdrop />
    <Graphic />
    <Face />
    <BigWord />
    <Arrow />
    <Follow />
    <Hud />
    <Stopwatch />
    <Captions />
    {getStaticFiles().some((x) => x.name === "music/track.mp3") ? (
      <Audio src={staticFile("music/track.mp3")} volume={musicVolume} />
    ) : null}
    {SFX.map(([name, at, volume], i) => (
      <Sequence key={`${name}${at}${i}`} from={Math.max(at, 0)} layout="none">
        <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
      </Sequence>
    ))}
  </AbsoluteFill>
);

export const Cover5: React.FC = () => (
  <AbsoluteFill style={{ background: INK }}>
    <Img src={staticFile("reel5/cover_face.jpg")} style={{ position: "absolute", width: 1080, height: 1920, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(23,16,11,0.85) 0%, rgba(23,16,11,0.2) 45%, rgba(23,16,11,0) 60%, rgba(23,16,11,0.7) 100%)" }} />
    <div style={{ position: "absolute", top: 300, left: 60, right: 60, textAlign: "center", fontFamily: display, lineHeight: 1.02, letterSpacing: "0.015em" }}>
      <div style={{ fontSize: 170, color: PAPER }}>MY PC SWIPES</div>
      <div style={{ fontSize: 170, color: CLAY }}>HINGE FOR ME</div>
    </div>
    <div style={{ position: "absolute", top: 1440, left: 0, right: 0, textAlign: "center" }}>
      <span style={{ display: "inline-block", background: PAPER, color: INK, fontFamily: body, fontWeight: 900, fontSize: 72, padding: "16px 34px 20px", borderRadius: 18, transform: "rotate(-2deg)" }}>
        3 problems I had to solve
      </span>
    </div>
  </AbsoluteFill>
);
