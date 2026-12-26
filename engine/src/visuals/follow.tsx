import { mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ before?: string; after?: string }>) => {
  const tap = cues[0] ?? 14;
  const on = f >= tap;
  const press = on ? mix(0.88, 1, pop(f, tap, style)) : 1;
  return (
    <span style={{ fontFamily: style.fonts.body, fontWeight: 900, fontSize: 96, padding: "22px 70px 28px", borderRadius: 30, whiteSpace: "nowrap", background: on ? style.colors.card : style.colors.accent, color: on ? style.colors.paper : style.colors.ink, transform: `scale(${press})` }}>
      {on ? (props.after ?? "Following ✓") : (props.before ?? "Follow")}
    </span>
  );
};
