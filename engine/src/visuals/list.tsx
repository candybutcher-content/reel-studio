import { mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ items: string[]; ticks?: boolean }>) => (
  <div style={{ display: "grid", gap: 26, width: 860 }}>
    {props.items.map((item, i) => {
      const at = cues[i] ?? 4 + i * 14;
      const s = pop(f, at, style);
      const on = f >= at;
      return (
        <div key={i} style={{ display: "flex", alignItems: "center", gap: 28, fontFamily: style.fonts.body, fontWeight: 900, fontSize: 66, lineHeight: 1.1, color: style.colors.paper, opacity: on ? 1 : 0.28, transform: `translateX(${on ? mix(-36, 0, s) : 0}px)` }}>
          <span style={{ flex: "none", width: 84, textAlign: "center", fontFamily: style.fonts.display, fontSize: 92, lineHeight: 1, color: on ? style.colors.accent : undefined }}>
            {props.ticks && on ? "✓" : i + 1}
          </span>
          {item}
        </div>
      );
    })}
  </div>
);
