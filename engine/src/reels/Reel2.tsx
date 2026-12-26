import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { siClaude, siGmail, siGooglecalendar, siGoogledrive, siNotion } from "simple-icons";
import timeline from "./timeline_reel2.json";
import { CLAY, CLAY_LIGHT, INK, PAPER, fps } from "./theme";

const words = timeline.words;
const beats = timeline.segStarts;
const clean = (w: string) => w.replace(/[,.?]/g, "");
const fw = (text: string, nth = 0, seg?: number) =>
  Math.round(
    words.filter((w) => clean(w.w) === text && (seg === undefined || w.seg === seg))[nth].s * fps,
  );

const [HOOK, CLAUDE, BUILDQ, TERM, CODE, BGQ, DUET, MORNING, OPENAI, BOT, FOLLOW] = beats;
const END = timeline.frames;

const cue = {
  code: fw("Code", 0, 0),
  duet0: fw("Duet", 0, 0),
  confuse: fw("confuse"),
  difference: fw("So", 0, 0),
  browser: fw("browser"),
  type: fw("type", 0, 1),
  chat: fw("chat"),
  ideas: fw("ideas"),
  brainstorm: fw("brainstorm"),
  learn: fw("learn"),
  enter: fw("This", 0, 2),
  terminal: fw("terminal"),
  run: fw("run", 0, 3),
  typeCmd: fw("type", 0, 3),
  agent: fw("agent", 0, 4),
  read: fw("read"),
  edit: fw("edit"),
  commands: fw("commands"),
  test: fw("test"),
  projects: fw("projects"),
  duet: fw("Duet", 0, 6),
  email: fw("email"),
  calendar: fw("calendar"),
  apps: fw("apps"),
  summary: fw("summary"),
  drafted: fw("drafted"),
  approval: fw("approval"),
  actions: fw("actions"),
  openai: fw("OpenAI"),
  chatgpt: fw("ChatGPT"),
  codex: fw("Codex"),
  dots: fw("Dots"),
  chatbot: fw("chatbot"),
  more: fw("It's", 0, 9),
  follow: fw("Follow"),
  see: fw("see"),
};

const mono = "ui-monospace, Consolas, monospace";
const body = "Satoshi";
const display = "Tanker";

const pop = (f: number, at: number, stiffness = 200) =>
  spring({ frame: f - at, fps, config: { damping: 16, stiffness, mass: 0.6 } });

const typed = (f: number, at: number, text: string, cps = 22) =>
  text.slice(0, Math.max(0, Math.floor(((f - at) / fps) * cps)));

const Icon: React.FC<{ path: string; size: number; color?: string }> = ({ path, size, color = CLAY }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{ flex: "none" }}>
    <path d={path} fill={color} />
  </svg>
);

const Mark: React.FC<{ size: number; color?: string }> = ({ size, color }) => (
  <Icon path={siClaude.path} size={size} color={color} />
);

const Cursor: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <span
      style={{
        display: "inline-block",
        width: "0.55em",
        height: "1em",
        background: CLAY_LIGHT,
        verticalAlign: "-0.12em",
        marginLeft: "0.12em",
        opacity: Math.floor(f / 10) % 2 ? 0.3 : 1,
      }}
    />
  );
};

const Reveal: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties }> = ({
  at,
  children,
  style,
}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const s = pop(f, at, 320);
  return (
    <div
      style={{
        opacity: interpolate(s, [0, 1], [0, 1]),
        transform: `translateY(${interpolate(s, [0, 1], [14, 0])}px)`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

const Background: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: CLAY }}>
      <AbsoluteFill
        style={{
          background: `linear-gradient(118deg, rgba(255,214,170,${0.17 + 0.02 * Math.sin(f / 30)}) 0%, rgba(255,214,170,0) 52%, rgba(20,8,2,0.26) 100%)`,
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

const FULL = { scale: 1, x: 0, y: 40 };
const SPLIT = { scale: 1, x: 0, y: 420 };
const BOTV = Math.max(BOT, cue.dots + 16);
const SHOTS: [number, typeof FULL][] = [
  [HOOK, FULL],
  [CLAUDE, SPLIT],
  [BUILDQ, FULL],
  [TERM, SPLIT],
  [BGQ, FULL],
  [DUET, SPLIT],
  [BOTV, FULL],
];
const isFull = (f: number) => f < CLAUDE || (f >= BUILDQ && f < TERM) || (f >= BGQ && f < DUET) || f >= BOTV;

const Person: React.FC = () => {
  const f = useCurrentFrame();
  let idx = 0;
  SHOTS.forEach(([at], i) => {
    if (f >= at) idx = i;
  });
  const cur = SHOTS[idx][1];
  const prev = SHOTS[Math.max(idx - 1, 0)][1];
  const s = spring({ frame: f - SHOTS[idx][0], fps, config: { damping: 19, stiffness: 190, mass: 0.7 } });
  const mix = (a: number, b: number) => interpolate(s, [0, 1], [a, b]);
  return (
    <>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="tightEdge" colorInterpolationFilters="sRGB">
          <feComponentTransfer>
            <feFuncA type="linear" slope={1.6} intercept={-0.6} />
          </feComponentTransfer>
        </filter>
      </svg>
      <Img
        src={staticFile(`person/${String(Math.min(f, timeline.frames - 2)).padStart(5, "0")}.webp`)}
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: 1080,
          height: 1920,
          transformOrigin: "0 0",
          transform: `translate(${mix(prev.x, cur.x)}px, ${mix(prev.y, cur.y)}px) scale(${mix(prev.scale, cur.scale)})`,
          filter: "url(#tightEdge)",
        }}
      />
    </>
  );
};

type Line = { text: string; size: number; color?: string; at?: number };
const measure = document.createElement("canvas").getContext("2d") as CanvasRenderingContext2D;
const fitted = (text: string, size: number) => {
  measure.font = "400 100px Tanker";
  const width = measure.measureText(text).width + text.length * 1.5;
  return Math.min(size, Math.floor((940 / width) * 100));
};

const Slam: React.FC<{ from: number; to: number; y?: number; lines: Line[] }> = ({ from, to, y = 250, lines }) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  return (
    <div style={{ position: "absolute", top: y, left: 60, right: 60, textAlign: "center" }}>
      {lines.map((l) => {
        const at = l.at ?? from;
        const s = f < at ? 0 : pop(f, at, 240);
        return (
          <div
            key={l.text}
            style={{
              fontFamily: display,
              fontSize: fitted(l.text, l.size),
              lineHeight: 1.02,
              color: l.color ?? PAPER,
              letterSpacing: "0.015em",
              whiteSpace: "nowrap",
              opacity: f < at ? 0 : 1,
              transform: `scale(${interpolate(s, [0, 1], [1.14, 1])})`,
              transformOrigin: "50% 60%",
            }}
          >
            {l.text}
          </div>
        );
      })}
    </div>
  );
};

const cardBase: React.CSSProperties = {
  position: "absolute",
  left: 48,
  top: 236,
  width: 984,
  height: 720,
  boxSizing: "border-box",
  borderRadius: 30,
  padding: "34px 40px 74px",
  display: "flex",
  flexDirection: "column",
  gap: 16,
  overflow: "hidden",
  boxShadow: "0 18px 50px rgba(58,21,8,0.33)",
};

const Enter: React.FC<{ from: number; to: number; children: React.ReactNode }> = ({ from, to, children }) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  const s = pop(f, from, 220);
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        transform: `translateY(${interpolate(s, [0, 1], [-70, 0])}px)`,
        opacity: interpolate(s, [0, 0.4], [0, 1], { extrapolateRight: "clamp" }),
      }}
    >
      {children}
    </div>
  );
};

const Header: React.FC<{ name: string; note: string; stop?: number; color?: string }> = ({ name, note, stop, color }) => (
  <div style={{ display: "flex", alignItems: "baseline", gap: 22, color }}>
    <span style={{ fontFamily: display, fontSize: 80, lineHeight: 1, letterSpacing: "0.02em", whiteSpace: "nowrap" }}>{name}</span>
    <span style={{ fontFamily: body, fontWeight: 900, fontSize: 34, opacity: 0.72 }}>{note}</span>
    {stop !== undefined && (
      <div style={{ marginLeft: "auto", display: "flex", gap: 22, alignItems: "center", alignSelf: "center" }}>
        {[0, 1, 2].map((i) =>
          i === stop ? (
            <Mark key={i} size={58} />
          ) : (
            <div
              key={i}
              style={{
                width: 18,
                height: 18,
                borderRadius: 9,
                boxSizing: "border-box",
                border: `3px solid ${CLAY}`,
                background: i < stop ? CLAY : "transparent",
              }}
            />
          ),
        )}
      </div>
    )}
  </div>
);

const ClaudeCard: React.FC = () => {
  const f = useCurrentFrame();
  const url = typed(f, cue.type - 4, "claude.ai", 16);
  const reply = typed(
    f,
    cue.brainstorm,
    "Love it! Here are 5 ideas we can brainstorm together. First, a study planner that...",
    44,
  );
  return (
    <div style={{ ...cardBase, background: "#F5EDE3", color: "#2b211a" }}>
      <div
        style={{
          background: "#E6DACC",
          borderRadius: 40,
          padding: "12px 28px",
          fontFamily: body,
          fontWeight: 700,
          fontSize: 36,
          color: "#5b4a3c",
          marginTop: -6,
          height: 48,
          lineHeight: "48px",
        }}
      >
        {url}
      </div>
      <Header name="CLAUDE" note="1 of 3" stop={0} />
      <Reveal at={cue.chat} style={{ alignSelf: "flex-end" }}>
        <div
          style={{
            background: "#E6DACC",
            padding: "16px 28px",
            borderRadius: 26,
            fontFamily: body,
            fontWeight: 700,
            fontSize: 52,
          }}
        >
          I want to build an app
        </div>
      </Reveal>
      {f >= cue.brainstorm - 4 && (
        <div style={{ display: "flex", gap: 22, fontFamily: body, fontWeight: 700, fontSize: 50, lineHeight: 1.26 }}>
          <Mark size={58} />
          <div>{reply}</div>
        </div>
      )}
    </div>
  );
};

const CMD = "npm install -g @anthropic-ai/claude-code";

const TermCard: React.FC = () => {
  const f = useCurrentFrame();
  const cmd = typed(f, cue.run, CMD, 34);
  const [first, second] = [cmd.slice(0, 15), cmd.slice(15)];
  const claudeAt = cue.typeCmd;
  const lineStyle: React.CSSProperties = { fontSize: 54, lineHeight: 1.28, whiteSpace: "nowrap" };
  return (
    <div style={{ ...cardBase, background: "#100B08", color: PAPER, fontFamily: mono, gap: 6, border: "2px solid #3a2a20" }}>
      <Header name="TERMINAL" note="2 of 3" stop={1} />
      <div style={lineStyle}>
        <span style={{ color: "#c4b2a3" }}>$</span> {first}
        {f < cue.run && <Cursor />}
      </div>
      <div style={{ ...lineStyle, paddingLeft: 66 }}>
        {second}
        {f >= cue.run && cmd.length < CMD.length && <Cursor />}
      </div>
      {f >= cue.run + 38 && <div style={{ ...lineStyle, color: "#8fd19e" }}>✓ installed</div>}
      {f >= claudeAt && (
        <div style={{ fontSize: 92, lineHeight: 1.1, marginTop: 24 }}>
          <span style={{ color: "#c4b2a3" }}>$</span>{" "}
          <span style={{ color: CLAY_LIGHT }}>{typed(f, claudeAt, "claude", 14)}</span>
          <Cursor />
        </div>
      )}
    </div>
  );
};

const CodeCard: React.FC = () => {
  const f = useCurrentFrame();
  const prompt = typed(f, CODE + 6, "make me a to-do list app", 34);
  const sent = cue.agent + 6;
  return (
    <div style={{ ...cardBase, background: "#100B08", color: PAPER, fontFamily: mono, border: "2px solid #3a2a20" }}>
      <Header name="CLAUDE CODE" note="2 of 3" stop={1} />
      <div
        style={{
          display: "flex",
          gap: 18,
          alignItems: "center",
          border: `3px solid ${CLAY}`,
          borderRadius: 16,
          padding: "16px 24px",
          fontSize: 38,
          fontWeight: 700,
        }}
      >
        <Mark size={48} />
        Welcome to Claude Code
      </div>
      <div
        style={{
          border: "3px solid #5b4a3c",
          borderRadius: 14,
          padding: "20px 24px",
          fontSize: 50,
          fontWeight: 700,
          whiteSpace: "nowrap",
        }}
      >
        <span style={{ color: CLAY_LIGHT }}>&gt;</span> {prompt}
        {f < sent && <Cursor />}
      </div>
      <Reveal at={sent}>
        <div style={{ fontSize: 46, color: "#c4b2a3" }}>● AI coding agent working…</div>
      </Reveal>
    </div>
  );
};

const FILES: [string, number, number][] = [
  ["src", 1, cue.read],
  ["App.jsx", 2, cue.read + 5],
  ["TodoItem.jsx", 2, cue.read + 10],
  ["main.jsx", 2, cue.read + 15],
  ["App.css", 2, cue.edit + 4],
  ["index.html", 1, cue.edit + 10],
  ["package.json", 1, cue.edit + 16],
];
const SOURCE = [
  "export default function App() {",
  "  const [todos, setTodos] =",
  "    useState([]);",
  "",
  "  return (",
  "    <main>",
  "      <h1>My To-Dos</h1>",
  "      <TodoList items={todos} />",
];

const TodoApp: React.FC = () => {
  const f = useCurrentFrame();
  const ticked = f >= cue.projects + 14;
  const items = [
    ["Record reel 3", ticked],
    ["Submit assignment", false],
    ["Call home", false],
  ] as const;
  return (
    <div
      style={{
        background: PAPER,
        color: INK,
        padding: "14px 26px",
        display: "flex",
        flexDirection: "column",
        gap: 12,
        height: "100%",
        boxSizing: "border-box",
      }}
    >
      <div style={{ background: "#e6dacc", borderRadius: 20, padding: "6px 16px", fontFamily: mono, fontWeight: 700, fontSize: 25, color: "#5b4a3c" }}>
        localhost:5173
      </div>
      <div style={{ fontFamily: display, fontSize: 62, lineHeight: 1, letterSpacing: "0.02em", marginTop: 4 }}>MY TO-DOS</div>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          border: "3px solid #d8c7b6",
          borderRadius: 12,
          padding: "8px 16px",
          fontFamily: body,
          fontWeight: 700,
          fontSize: 29,
          color: "#7a6858",
        }}
      >
        Add a task<b style={{ color: CLAY, fontWeight: 900 }}>+</b>
      </div>
      {items.map(([text, done]) => (
        <div
          key={text}
          style={{
            display: "flex",
            gap: 14,
            alignItems: "center",
            fontFamily: body,
            fontWeight: 700,
            fontSize: 33,
            color: done ? "#9b8a7b" : INK,
            textDecoration: done ? "line-through" : "none",
          }}
        >
          <div
            style={{
              width: 30,
              height: 30,
              boxSizing: "border-box",
              border: `4px solid ${CLAY}`,
              borderRadius: 8,
              background: done ? CLAY : "transparent",
              flex: "none",
            }}
          />
          {text}
        </div>
      ))}
    </div>
  );
};

const VsCard: React.FC = () => {
  const f = useCurrentFrame();
  const appIn = interpolate(pop(f, cue.projects - 4, 200), [0, 1], [640, 0]);
  const shown = typed(f, cue.edit, SOURCE.join("\n"), 70);
  const status = f >= cue.test ? "✓ 8 tests passed" : f >= cue.commands - 4 ? "$ npm run dev" : "";
  return (
    <div style={{ ...cardBase, background: "#1e1e1e", color: "#d4d4d4", padding: "0 0 60px", gap: 0 }}>
      <div style={{ background: "#2d2d2d", fontFamily: body, fontWeight: 700, fontSize: 28, color: "#bbb", textAlign: "center", padding: 14 }}>
        todo-app — Visual Studio Code
      </div>
      <div style={{ display: "flex", flex: 1, minHeight: 0 }}>
        <div style={{ width: 64, background: "#333", display: "flex", flexDirection: "column", gap: 26, padding: "26px 16px", boxSizing: "border-box" }}>
          {[PAPER, "#777", "#777"].map((c, i) => (
            <div key={i} style={{ height: 32, borderRadius: 6, background: c }} />
          ))}
        </div>
        <div style={{ width: 370, background: "#252526", padding: "20px 22px", boxSizing: "border-box", fontFamily: body, fontWeight: 700, fontSize: 33, lineHeight: 1.5 }}>
          <div style={{ fontWeight: 900, fontSize: 25, letterSpacing: "0.08em", color: "#aaa", marginBottom: 12 }}>EXPLORER</div>
          <div>▾ todo-app</div>
          {FILES.map(([name, depth, at]) => (
            <Reveal key={name} at={at}>
              <div style={{ paddingLeft: depth * 26, color: name === "src" ? "#d4d4d4" : "#73c991", whiteSpace: "nowrap" }}>
                {name === "src" ? "▾ src" : name}
              </div>
            </Reveal>
          ))}
        </div>
        <div style={{ flex: 1, position: "relative", overflow: "hidden" }}>
          <div style={{ display: "inline-block", borderBottom: `3px solid ${CLAY}`, padding: "12px 24px", fontFamily: body, fontWeight: 700, fontSize: 28 }}>
            App.jsx
          </div>
          <pre style={{ margin: 0, padding: "18px 20px", fontFamily: mono, fontWeight: 700, fontSize: 25, lineHeight: 1.42, color: "#dcdcaa" }}>{shown}</pre>
          {status && (
            <div
              style={{
                position: "absolute",
                left: 0,
                right: 0,
                bottom: 0,
                background: "#100B08",
                borderTop: "2px solid #3a2a20",
                padding: "14px 20px",
                fontFamily: mono,
                fontWeight: 700,
                fontSize: 30,
                color: status.startsWith("✓") ? "#8fd19e" : PAPER,
              }}
            >
              {status}
            </div>
          )}
          <div style={{ position: "absolute", inset: 0, transform: `translateX(${appIn}px)` }}>
            <TodoApp />
          </div>
        </div>
      </div>
    </div>
  );
};

const Note: React.FC<{ title: string; text: string }> = ({ title, text }) => (
  <div style={{ background: "#241912", borderRadius: 20, padding: "14px 24px", fontFamily: body, fontWeight: 700, fontSize: 40, lineHeight: 1.25 }}>
    <div style={{ fontWeight: 900, color: CLAY_LIGHT, fontSize: 28 }}>{title}</div>
    {text}
  </div>
);

const APPS: [string, string, number][] = [
  ["Gmail", siGmail.path, cue.email],
  ["Calendar", siGooglecalendar.path, cue.calendar],
  ["Drive", siGoogledrive.path, cue.apps],
  ["Notion", siNotion.path, cue.apps + 5],
];

const DuetCard: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <div style={{ ...cardBase, background: "#120C09", color: PAPER }}>
      <Header name="CLAUDE DUET" note="3 of 3" />
      <div style={{ fontFamily: body, fontWeight: 900, fontSize: 46, lineHeight: 1.15, maxWidth: 560, marginBottom: 8 }}>
        A proactive AI agent that works in the background
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 18 }}>
        {APPS.map(([name, path, at]) => {
          const s = f < at ? 0 : pop(f, at, 280);
          return (
            <div
              key={name}
              style={{
                opacity: s,
                transform: `scale(${interpolate(s, [0, 1], [0.8, 1])})`,
                background: "#241912",
                borderRadius: 20,
                padding: "26px 8px 20px",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 12,
                fontFamily: body,
                fontWeight: 900,
                fontSize: 30,
              }}
            >
              <Icon path={path} size={72} color={PAPER} />
              {name}
              <div style={{ fontWeight: 700, fontSize: 24, color: "#8fd19e" }}>✓ connected</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

const MorningCard: React.FC = () => {
  const f = useCurrentFrame();
  const done = f >= cue.actions + 6;
  const press = interpolate(f, [cue.actions + 1, cue.actions + 6, cue.actions + 11], [1, 0.92, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const button: React.CSSProperties = { fontFamily: body, fontWeight: 900, fontSize: 40, padding: "14px 40px", borderRadius: 16 };
  return (
    <div style={{ ...cardBase, background: "#120C09", color: PAPER, gap: 14 }}>
      <Header name="7:00 AM" note="Good morning" />
      <Reveal at={cue.summary}>
        <Note title="Summary" text="3 important emails, 1 meeting moved" />
      </Reveal>
      <Reveal at={cue.drafted - 4}>
        <Note title="✓ Done" text="2 replies drafted" />
      </Reveal>
      <Reveal at={cue.approval - 6}>
        <div style={{ display: "flex", gap: 18, alignItems: "center", marginTop: 4 }}>
          <div style={{ fontFamily: body, fontWeight: 900, fontSize: 36, flex: 1 }}>Send reply to your professor?</div>
          <div style={{ ...button, background: done ? "#8fd19e" : CLAY, color: INK, transform: `scale(${press})` }}>
            {done ? "✓ Sent" : "Approve"}
          </div>
        </div>
      </Reveal>
    </div>
  );
};

const STAR = Array.from({ length: 32 }, (_, i) => {
  const r = i % 2 ? 80 : 96;
  const a = (i * Math.PI) / 16;
  return `${(r * Math.cos(a)).toFixed(1)},${(r * Math.sin(a)).toFixed(1)}`;
}).join(" ");

const Star: React.FC = () => {
  const f = useCurrentFrame();
  if (f < cue.duet || f >= MORNING) return null;
  const s = spring({ frame: f - cue.duet, fps, config: { damping: 11, stiffness: 320, mass: 0.5 } });
  const wobble = 9 + 3 * Math.sin((f - cue.duet) / 14);
  return (
    <div
      style={{
        position: "absolute",
        right: 26,
        top: 150,
        width: 330,
        height: 330,
        transform: `rotate(${wobble}deg) scale(${interpolate(s, [0, 1], [2.1, 1])})`,
      }}
    >
      <svg viewBox="-100 -100 200 200" style={{ position: "absolute", inset: 0 }}>
        <polygon points={STAR} fill={PAPER} />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center", color: INK }}>
        <div style={{ fontFamily: display, fontSize: 60, lineHeight: 1, letterSpacing: "0.02em" }}>
          RESEARCH
          <br />
          PREVIEW
        </div>
        <div style={{ fontFamily: body, fontWeight: 900, fontSize: 26, marginTop: 8 }}>Join the waitlist</div>
      </div>
    </div>
  );
};

const TILES: [string, string, number][] = [
  ["Claude", "ChatGPT", cue.chatgpt],
  ["Claude Code", "Codex", cue.codex],
  ["Claude Duet", "Dots", cue.dots],
];

const OpenAiCard: React.FC = () => {
  const f = useCurrentFrame();
  const open = f >= cue.openai;
  return (
    <div style={{ ...cardBase, background: PAPER, color: INK }}>
      <Header name={open ? "OPENAI" : "ANTHROPIC"} note={open ? "has its own" : "isn't the only one"} />
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 18, marginTop: 60 }}>
        {TILES.map(([claude, rival, at], i) => {
          const swapped = f >= at;
          const s = swapped ? pop(f, at, 280) : pop(f, OPENAI + i * 5, 280);
          return (
            <div
              key={claude}
              style={{
                transform: `scale(${interpolate(s, [0, 1], [0.8, 1])})`,
                opacity: interpolate(s, [0, 1], [0.3, 1]),
                background: swapped ? INK : "#fff8ef",
                color: swapped ? PAPER : INK,
                border: `4px solid ${INK}`,
                borderRadius: 20,
                padding: "84px 12px",
                textAlign: "center",
                display: "flex",
                flexDirection: "column",
                gap: 12,
              }}
            >
              <div style={{ fontFamily: body, fontWeight: 900, fontSize: swapped ? 50 : 40, lineHeight: 1.1 }}>{swapped ? rival : claude}</div>
              {swapped && <div style={{ fontFamily: body, fontWeight: 700, fontSize: 28, color: "#c4b2a3" }}>vs {claude}</div>}
            </div>
          );
        })}
      </div>
    </div>
  );
};

const FollowButton: React.FC = () => {
  const f = useCurrentFrame();
  if (f < FOLLOW || f >= cue.see) return null;
  const s = pop(f, FOLLOW, 200);
  const tapped = f >= cue.follow + 8;
  return (
    <div style={{ position: "absolute", top: 330, left: 0, right: 0, display: "flex", justifyContent: "center", transform: `translateY(${interpolate(s, [0, 1], [-60, 0])}px)` }}>
      <div
        style={{
          fontFamily: body,
          fontWeight: 900,
          fontSize: 104,
          lineHeight: 1,
          color: tapped ? PAPER : INK,
          background: tapped ? INK : PAPER,
          padding: "30px 74px 34px",
          borderRadius: 34,
        }}
      >
        {tapped ? "Following" : "Follow"}
      </div>
    </div>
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
      /[,.?]$/.test(w.w) ||
      next.seg !== w.seg ||
      cur.length === 4 ||
      cur.map((c) => c.w).join(" ").length + next.w.length > 24;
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
  const s = pop(f, start, 300);
  return (
    <div
      style={{
        position: "absolute",
        top: isFull(f) ? 1440 : 912,
        left: 48,
        right: 48,
        textAlign: "center",
        transform: `translateY(${interpolate(s, [0, 1], [12, 0])}px)`,
      }}
    >
      <span
        style={{
          display: "inline-block",
          background: PAPER,
          color: INK,
          fontFamily: body,
          fontWeight: 900,
          fontSize: 64,
          lineHeight: 1.1,
          padding: "12px 24px 14px",
          borderRadius: 14,
        }}
      >
        {c.map((w, i) => {
          const active = t >= w.s && (i === c.length - 1 || t < c[i + 1].s);
          return (
            <span key={i}>
              <span style={{ background: active ? CLAY : "transparent", padding: "0 10px", borderRadius: 8 }}>{clean(w.w)}</span>
              {i < c.length - 1 ? " " : ""}
            </span>
          );
        })}
      </span>
    </div>
  );
};

const keys = (from: number, to: number, step: number) =>
  Array.from({ length: Math.ceil((to - from) / step) }, (_, i) => from + i * step);

const SFX: [string, number, number][] = [
  ["pop", HOOK + 2, 0.3],
  ["pop", cue.code, 0.3],
  ["pop", cue.duet0, 0.3],
  ["whoosh", cue.confuse - 3, 0.24],
  ["thud", cue.difference, 0.4],
  ["whoosh", CLAUDE - 3, 0.3],
  ...keys(cue.type - 4, cue.type + 12, 4).map((at): [string, number, number] => ["tick", at, 0.12]),
  ["pop", cue.chat, 0.2],
  ["whoosh", BUILDQ - 3, 0.3],
  ["thud", cue.enter, 0.4],
  ["whoosh", TERM - 3, 0.26],
  ...keys(cue.run, cue.run + 36, 4).map((at): [string, number, number] => ["tick", at, 0.12]),
  ...keys(cue.typeCmd, cue.typeCmd + 14, 4).map((at): [string, number, number] => ["tick", at, 0.16]),
  ["whoosh", CODE - 3, 0.26],
  ...keys(CODE + 6, CODE + 26, 4).map((at): [string, number, number] => ["tick", at, 0.12]),
  ["click", cue.agent + 6, 0.5],
  ["whoosh", cue.read - 3, 0.24],
  ...FILES.map(([, , at]): [string, number, number] => ["tick", at, 0.22]),
  ["pop", cue.test, 0.26],
  ["whoosh", cue.projects - 4, 0.24],
  ["click", cue.projects + 14, 0.5],
  ["whoosh", BGQ - 3, 0.3],
  ["whoosh", DUET - 3, 0.26],
  ["thud", cue.duet, 0.5],
  ...APPS.map(([, , at]): [string, number, number] => ["pop", at, 0.22]),
  ["whoosh", MORNING - 3, 0.26],
  ["pop", cue.summary, 0.22],
  ["pop", cue.drafted - 4, 0.22],
  ["click", cue.actions + 6, 0.55],
  ["whoosh", OPENAI - 3, 0.26],
  ["pop", cue.chatgpt, 0.26],
  ["pop", cue.codex, 0.26],
  ["pop", cue.dots, 0.26],
  ["whoosh", BOTV - 3, 0.3],
  ["pop", cue.chatbot, 0.3],
  ["pop", cue.more, 0.26],
  ["click", cue.follow + 8, 0.55],
];

export const Reel2: React.FC = () => (
  <AbsoluteFill style={{ background: CLAY, overflow: "hidden" }}>
    <Background />

    <Slam
      from={HOOK}
      to={cue.confuse - 6}
      y={150}
      lines={[
        { text: "CLAUDE", size: 170, color: INK },
        { text: "CLAUDE CODE", size: 150, at: cue.code },
        { text: "CLAUDE DUET", size: 150, color: INK, at: cue.duet0 },
      ]}
    />
    <Slam
      from={cue.confuse - 6}
      to={cue.difference - 4}
      lines={[
        { text: "EVERYONE", size: 150, color: INK },
        { text: "CONFUSES THEM", size: 180 },
      ]}
    />
    <Slam
      from={cue.difference - 4}
      to={CLAUDE}
      lines={[
        { text: "WHAT'S THE", size: 150, color: INK },
        { text: "DIFFERENCE?", size: 200 },
      ]}
    />
    <Slam
      from={BUILDQ}
      to={cue.enter}
      lines={[
        { text: "WANT TO BUILD", size: 150, color: INK },
        { text: "SOMETHING?", size: 200 },
      ]}
    />
    <Slam
      from={cue.enter}
      to={TERM}
      lines={[
        { text: "ENTER", size: 150, color: INK },
        { text: "CLAUDE CODE", size: 190 },
      ]}
    />
    <Slam
      from={BGQ}
      to={DUET}
      lines={[
        { text: "WHAT IF IT WORKS", size: 150, color: INK },
        { text: "IN THE BACKGROUND?", size: 170 },
      ]}
    />
    <Slam
      from={BOTV}
      to={cue.more}
      lines={[
        { text: "NOT JUST A", size: 150, color: INK },
        { text: "CHATBOT", size: 210 },
      ]}
    />
    <Slam
      from={cue.more}
      to={FOLLOW}
      lines={[
        { text: "IT'S SO", size: 150, color: INK },
        { text: "MUCH MORE", size: 210 },
      ]}
    />
    <FollowButton />
    <Slam
      from={cue.see}
      to={END}
      lines={[
        { text: "SEE YOU IN", size: 150, color: INK },
        { text: "THE NEXT ONE", size: 180 },
      ]}
    />

    <Person />

    <Enter from={CLAUDE} to={BUILDQ}>
      <ClaudeCard />
    </Enter>
    <Enter from={TERM} to={CODE}>
      <TermCard />
    </Enter>
    <Enter from={CODE} to={cue.read - 3}>
      <CodeCard />
    </Enter>
    <Enter from={cue.read - 3} to={BGQ}>
      <VsCard />
    </Enter>
    <Enter from={DUET} to={MORNING}>
      <DuetCard />
    </Enter>
    <Enter from={MORNING} to={OPENAI}>
      <MorningCard />
    </Enter>
    <Enter from={OPENAI} to={BOTV}>
      <OpenAiCard />
    </Enter>
    <Star />
    <Captions />

    <Audio src={staticFile("voice.wav")} />
    {SFX.map(([name, at, volume], i) => (
      <Sequence key={`${name}${at}${i}`} from={Math.max(at, 0)} layout="none">
        <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
