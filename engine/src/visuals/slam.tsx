import { Display, fit, mix, pop, type VisualProps } from "../editor/kit";

export default ({ props, cues, f, style }: VisualProps<{ lines: string[]; accent?: number }>) => (
  <div>
    {props.lines.map((line, i) => {
      const at = cues[i] ?? i * 6;
      const s = pop(f, at, style);
      return (
        <Display key={i} style={style} size={fit(line.replaceAll(" ", "_"), 940, 260)} color={i === (props.accent ?? props.lines.length - 1) ? style.colors.accent : undefined} css={{ whiteSpace: "nowrap", opacity: f >= at ? 1 : 0, textShadow: "0 6px 24px rgba(0,0,0,.6)", transform: `scale(${mix(1.6, 1, s)}) rotate(${mix(-5, 0, s)}deg)` }}>
          {line}
        </Display>
      );
    })}
  </div>
);
