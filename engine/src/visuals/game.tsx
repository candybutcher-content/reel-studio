import { interpolate, random } from "remotion";
import { clamp, type Style, type VisualProps } from "../editor/kit";

type Game = { label?: string; plain?: boolean; sparks?: boolean; end?: "eat" | "cross" | "crash" };
type Point = [number, number];

const COLS = 12, ROWS = 10;
const ROUTES = {
  eat: { from: [1, 6], moves: "RRRRRUUURRRRDDDDDLLLLLLLUU", length: 4, food: [6, 15], key: 6 },
  cross: { from: [1, 5], moves: "RRRRRRRDDLLLLUUUUU", length: 17, food: [], key: 15 },
  crash: { from: [1, 8], moves: "RRRRRUUUURRRRR", length: 8, food: [5], key: 14 },
} as const;
const STEP: Record<string, Point> = { R: [1, 0], L: [-1, 0], U: [0, -1], D: [0, 1] };

const Board = ({ game, cue, f, cell, style }: { game: Game; cue: number; f: number; cell: number; style: Style }) => {
  const end = game.end ?? "eat";
  const route = ROUTES[end];
  const path: Point[] = [[...route.from]];
  for (const m of route.moves) path.push([path[path.length - 1][0] + STEP[m][0], path[path.length - 1][1] + STEP[m][1]]);
  // The key step (the bite, the crossing or the wall) lands on the cue. A crossing freezes just past the body.
  const t = end === "eat" ? Math.min((route.key * f) / cue, path.length - 1.01) : end === "cross" ? Math.min(route.key + 1.4, (route.key * f) / cue) : route.key * Math.min(1, f / cue) ** 1.5;
  const at = (s: number): Point => {
    const c = Math.max(0, Math.min(path.length - 1, s)), i = Math.floor(c), n = path[Math.min(i + 1, path.length - 1)];
    return [path[i][0] + (n[0] - path[i][0]) * (c - i) + Math.min(0, s), path[i][1] + (n[1] - path[i][1]) * (c - i)];
  };
  const eaten = route.food.filter((s) => s <= t).length;
  const food = route.food[eaten] === undefined ? null : path[route.food[eaten]];
  const since = f - cue, hit = since >= 0;
  const shake = end === "crash" && hit ? interpolate(since, [0, 14], [16, 0], clamp) : 0;
  const [snake, back, dot] = game.plain ? ["#3FA66B", "#D9DDD6", "#C23B3B"] : ["#F26A2E", "#120D0A", "#FFE1B0"];
  const [hx, hy] = path[route.key];
  return (
    <div style={{ position: "relative", width: COLS * cell, height: ROWS * cell, background: back, overflow: "hidden", transform: `translate(${shake * Math.sin(f * 2.6)}px, ${shake * Math.cos(f * 3.1)}px)` }}>
      {food ? <div style={{ position: "absolute", left: food[0] * cell + cell * 0.18, top: food[1] * cell + cell * 0.18, width: cell * 0.64, height: cell * 0.64, borderRadius: game.plain ? 0 : "50%", background: dot }} /> : null}
      {Array.from({ length: route.length + eaten }, (_, k) => {
        const [x, y] = at(t - k);
        return <div key={k} style={{ position: "absolute", left: x * cell + 1, top: y * cell + 1, width: cell - 2, height: cell - 2, borderRadius: game.plain ? 0 : cell * 0.26, background: k ? snake : game.plain ? "#2B7D4D" : "#FFB07A", opacity: game.plain ? 1 : 1 - k * 0.035 }} />;
      }).reverse()}
      {game.sparks && end === "eat" && hit && since < 20 ? Array.from({ length: 18 }, (_, i) => {
        const a = random(`a${i}`) * Math.PI * 2, r = cell * (0.4 + (1 + random(`r${i}`) * 2) * (since / 20));
        return <div key={i} style={{ position: "absolute", left: (hx + 0.5) * cell + Math.cos(a) * r, top: (hy + 0.5) * cell + Math.sin(a) * r, width: cell * 0.17, height: cell * 0.17, background: i % 3 ? "#FFB07A" : "#FFF1D6", opacity: 1 - since / 20 }} />;
      }) : null}
      {end === "cross" ? (
        <svg viewBox={`0 0 ${COLS} ${ROWS}`} style={{ position: "absolute", inset: 0 }}>
          <circle cx={4.5} cy={5.5} r={1.45} pathLength={1} fill="none" stroke={style.colors.alert} strokeWidth={0.2} strokeDasharray="1 1" strokeDashoffset={interpolate(since, [-3, 6], [1, 0], clamp)} />
        </svg>
      ) : null}
    </div>
  );
};

export default ({ props, cues, f, style, height }: VisualProps<{ games: Game[] }>) => {
  const two = props.games.length > 1;
  return (
    <div style={{ display: "flex", gap: 24 }}>
      {props.games.map((game, i) => (
        <div key={i}>
          {game.label ? <div style={{ height: 96, fontFamily: style.fonts.body, fontWeight: 900, fontSize: two ? 58 : 48, letterSpacing: "-0.02em", color: style.colors.paper, whiteSpace: "nowrap" }}>{game.label}</div> : null}
          <Board game={game} cue={cues[i] ?? cues[0] ?? 40} f={f} cell={two ? 39 : Math.min(70, Math.floor((height - (game.label ? 96 : 0)) / ROWS))} style={style} />
        </div>
      ))}
    </div>
  );
};
