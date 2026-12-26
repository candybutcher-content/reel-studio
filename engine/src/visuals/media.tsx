import { Img, OffthreadVideo, interpolate } from "remotion";
import { clamp, type VisualProps } from "../editor/kit";

type Props = { src: string; from?: number; fit?: "cover" | "contain"; width?: number; height?: number; mark?: [number, number, number, number] };

export default ({ props, cues, f, style, media }: VisualProps<Props>) => {
  const url = media + props.src.split("/").map(encodeURIComponent).join("/");
  const css = { width: "100%", height: "100%", objectFit: props.fit ?? "cover" } as const;
  const [x, y, w, h] = props.mark ?? [0, 0, 0, 0];
  const at = cues[0] ?? 12;
  return (
    <div style={{ position: "relative", width: props.width ?? 940, height: props.height ?? 700, maxHeight: "100%", borderRadius: 24, overflow: "hidden", transform: `scale(${interpolate(f, [0, 120], [1, 1.03], clamp)})` }}>
      {/\.(png|jpe?g|webp|gif)$/i.test(props.src) ? <Img src={url} style={css} /> : <OffthreadVideo muted src={url} trimBefore={Math.round((props.from ?? 0) * 30)} style={css} />}
      {props.mark ? (
        <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
          <ellipse cx={x + w / 2} cy={y + h / 2} rx={w / 2} ry={h / 2} pathLength={1} fill="none" stroke={style.colors.accent} strokeWidth={9} vectorEffect="non-scaling-stroke" strokeDasharray="1 1" strokeDashoffset={interpolate(f, [at, at + 10], [1, 0], clamp)} />
        </svg>
      ) : null}
    </div>
  );
};
