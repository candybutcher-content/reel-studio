import { Display, fit, mix, pop, type VisualProps } from "../editor/kit";

type Side = { title: string; score?: string; lines: string[] };

export default ({ props, cues, f, style }: VisualProps<{ left: Side; right: Side; winner?: "left" | "right" }>) => (
  <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 28, width: 960 }}>
    {(["left", "right"] as const).map((side, i) => {
      const at = cues[i] ?? i * 10;
      const s = pop(f, at, style);
      const wins = props.winner === side && f >= (cues[2] ?? at + 30);
      return (
        <div key={side} style={{ background: wins ? style.colors.accent : style.colors.card, color: wins ? style.colors.ink : style.colors.paper, borderRadius: 24, padding: "40px 30px", minHeight: 420, opacity: f >= at ? 1 : 0, transform: `translateY(${mix(70, 0, s)}px)` }}>
          <Display style={style} size={fit(props[side].title.replaceAll(" ", "_"), 390, 110)} color="inherit" css={{ whiteSpace: "nowrap" }}>{props[side].title}</Display>
          {props[side].score ? <Display style={style} size={250} color="inherit" css={{ marginTop: 40 }}>{props[side].score}</Display> : null}
          {props[side].lines.map((line, n) => (
            <div key={n} style={{ marginTop: 24, fontFamily: style.fonts.body, fontWeight: 700, fontSize: 42, lineHeight: 1.2, textAlign: "center" }}>{line}</div>
          ))}
        </div>
      );
    })}
  </div>
);
