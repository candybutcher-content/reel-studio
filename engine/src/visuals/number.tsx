import { Easing, interpolate } from "remotion";
import { Display, clamp, fit, mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, frames, style }: VisualProps<{ value: number; before?: string; after?: string; label?: string }>) => {
  const at = cues[0] ?? 0;
  const end = at + Math.max(8, Math.min(36, frames - at - 14));
  // The easing curve stops at 0.999, which would leave 300 showing as 299.
  const n = f >= end ? props.value : props.value * interpolate(f, [at, end], [0, 1], { ...clamp, easing: Easing.out(Easing.exp) });
  const decimals = String(props.value).split(".")[1]?.length ?? 0;
  const show = (v: number) => `${props.before ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: decimals, maximumFractionDigits: decimals })}${props.after ?? ""}`;
  const land = pop(f, end - 2, style);
  return (
    <div style={{ transform: `scale(${mix(1, 1.06, land)})` }}>
      <Display style={style} size={fit(show(props.value), 940, 380)} color={style.colors.accent}>{show(n)}</Display>
      {props.label ? <Display style={style} size={fit(props.label.replaceAll(" ", "_"), 900, 96)}>{props.label}</Display> : null}
    </div>
  );
};
