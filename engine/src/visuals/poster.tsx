import { Img, interpolate, staticFile } from "remotion";
import { FPS, clamp, mix, pop, type VisualProps } from "../editor/kit";

type Props = { prop: string; strong?: string | string[]; shape?: "circle" | "square"; size?: number; tilt?: number };

const norm = (w: string) => w.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");

// The spoken words are the headline: each one lands as it is said, and the strong phrase gets its own line.
export default ({ props, f, style, words }: VisualProps<Props>) => {
  const { colors, fonts } = style;
  const lines: (typeof words)[] = [[]];
  words.forEach((w, i) => {
    lines[lines.length - 1].push(w);
    if (words[i + 1] && (/[.?!]$/.test(w.w) || (/,$/.test(w.w) && lines[lines.length - 1].length > 4))) lines.push([]);
  });
  const line = lines.filter((l) => l.length && l[0].s * FPS - 2 <= f).pop() ?? lines[0];
  let start = -1, strong: string[] = [];
  for (const phrase of [props.strong ?? []].flat()) {
    const want = phrase.split(/\s+/).map(norm);
    const i = line.findIndex((_, n) => want.every((s, k) => line[n + k] && norm(line[n + k].w) === s));
    if (i >= 0) [start, strong] = [i, want];
  }
  const parts = start < 0 ? [{ big: false, ws: line }] : [
    { big: false, ws: line.slice(0, start) }, { big: true, ws: line.slice(start, start + strong.length) }, { big: false, ws: line.slice(start + strong.length) },
  ].filter((p) => p.ws.length);
  const size = props.size ?? 720;
  const shape = pop(f, 0, style), object = pop(f, 3, style);
  return (
    <div style={{ width: 960, height: "100%", display: "grid", gridTemplateRows: "350px 1fr" }}>
      <div style={{ alignSelf: "end", paddingBottom: 26, textAlign: "center", fontFamily: fonts.body, color: colors.paper, letterSpacing: "-0.03em" }}>
        {parts.map((p, n) => {
          const text = p.ws.map((w) => w.w).join(" ");
          return (
            <div key={n} style={{ fontWeight: p.big ? 900 : 700, fontSize: p.big ? Math.min(150, Math.floor(940 / (text.length * 0.5))) : 72, lineHeight: 1.06, textWrap: "balance" }}>
              {p.ws.map((w, i) => {
                const t = interpolate(f, [w.s * FPS - 2, w.s * FPS + 4], [0, 1], clamp);
                return <span key={i} style={{ display: "inline-block", whiteSpace: "pre", opacity: t, filter: `blur(${mix(10, 0, t)}px)`, transform: `translateY(${mix(20, 0, t)}px)` }}>{w.w}{i < p.ws.length - 1 ? " " : ""}</span>;
              })}
            </div>
          );
        })}
      </div>
      <div style={{ position: "relative" }}>
        <div style={{ position: "absolute", left: 480 - size * 0.44, top: 20, width: size * 0.88, height: size * 0.88, borderRadius: props.shape === "square" ? 0 : "50%", background: colors.accent, transform: `scale(${mix(0.72, 1, shape)})` }} />
        <Img src={staticFile(`props/${props.prop}.webp`)} style={{ position: "absolute", left: 480 - size / 2, top: 0, width: size, height: size, filter: "drop-shadow(0 26px 22px rgba(20,12,6,.35))", transform: `translateY(${mix(130, 0, object)}px) rotate(${(props.tilt ?? 0) + mix(-9, 0, object) + f * 0.025}deg) scale(${interpolate(f, [0, 150], [1, 1.05], clamp)})` }} />
      </div>
    </div>
  );
};
