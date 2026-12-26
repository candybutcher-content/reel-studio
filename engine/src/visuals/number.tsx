import { Easing, interpolate } from "remotion";
import { Display, clamp, fit, mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ value: number; before?: string; after?: string; label?: string }>) => {
  const at = cues[0] ?? 0;
  const n = props.value * interpolate(f, [at, at + 36], [0, 1], { ...clamp, easing: Easing.out(Easing.exp) });
  const decimals = String(props.value).split(".")[1]?.length ?? 0;
  const show = (v: number) => `${props.before ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: decimals, maximumFractionDigits: decimals })}${props.after ?? ""}`;
  const land = pop(f, at + 34, style);
  return (
    <div style={{ transform: `scale(${mix(1, 1.06, land)})` }}>
      <Display style={style} size={fit(show(props.value), 940, 380)} color={style.colors.accent}>{show(n)}</Display>
      {props.label ? <Display style={style} size={fit(props.label.replaceAll(" ", "_"), 900, 96)}>{props.label}</Display> : null}
    </div>
  );
};
