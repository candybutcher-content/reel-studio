import { interpolate } from "remotion";
import { clamp, typed, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ text: string; reply?: string[]; speed?: number }>) => {
  const start = cues[0] ?? 4;
  const speed = props.speed ?? 30;
  const text = typed(f, start, props.text, speed);
  const done = start + Math.ceil((props.text.length / speed) * 30);
  const mono = "Consolas, 'DejaVu Sans Mono', monospace";
  return (
    <div style={{ width: 920, background: "#0B0705", borderRadius: 24, padding: "44px 48px", fontFamily: mono, fontSize: 46, lineHeight: 1.35, color: style.colors.paper }}>
      <span style={{ color: style.colors.accent }}>&gt; </span>
      {text}
      <span style={{ opacity: f % 20 < 12 ? 1 : 0, color: style.colors.accent }}>▌</span>
      {(props.reply ?? []).map((line, i) => (
        <div key={i} style={{ marginTop: 18, color: style.colors.accentLight, opacity: interpolate(f, [cues[1 + i] ?? done + 6 + i * 10, (cues[1 + i] ?? done + 6 + i * 10) + 4], [0, 1], clamp) }}>
          {line}
        </div>
      ))}
    </div>
  );
};
