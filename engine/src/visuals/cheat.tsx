import { Img, staticFile } from "remotion";
import { mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ rows: { prop: string; word: string; means: string }[] }>) => (
  <div style={{ width: 960, display: "grid" }}>
    {props.rows.map((r, i) => {
      const at = cues[i] ?? 4 + i * 10;
      const s = pop(f, at, style), on = f >= at;
      return (
        <div key={i} style={{ height: 204, display: "grid", gridTemplateColumns: "230px 330px 1fr", alignItems: "center", borderTop: i ? `4px solid ${style.colors.card}` : undefined, color: style.colors.paper, opacity: on ? 1 : 0.22 }}>
          <Img src={staticFile(`props/${r.prop}.webp`)} style={{ width: 190, height: 190, transform: `scale(${on ? mix(0.7, 1, s) : 0.86})` }} />
          <span style={{ fontFamily: style.fonts.display, fontSize: 104, lineHeight: 1, letterSpacing: "0.01em", color: on ? style.colors.accent : undefined }}>{r.word}</span>
          <span style={{ fontFamily: style.fonts.body, fontWeight: 900, fontSize: 62, lineHeight: 1.05, letterSpacing: "-0.02em" }}>{r.means}</span>
        </div>
      );
    })}
  </div>
);
