import type { FC } from "react";
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Display, FPS, clamp, fit, mix, pop, type BeatProps } from "./kit";
import { visuals } from "./visuals";

const BOX = { left: 200, top: 1320, width: 680, height: 540 };

const Footage: FC<BeatProps> = ({ clips, media, proxy, layout, zoom, style }) => {
  const f = useCurrentFrame();
  const at = clips.reduce((n, c, i) => (c.from <= f ? i : n), 0);
  // Jump cuts inside a beat are hidden by alternating tight and wide framing.
  const scale = layout === "face" ? zoom + (at % 2) * 0.14 : 1.1;
  const settle = 1 + 0.05 * interpolate(f - (clips[at]?.from ?? 0), [0, 7], [1, 0], clamp);
  // Face shots zoom from the chin, so a tighter shot does not push the mouth under the captions.
  const drift = 1 + 0.03 * interpolate(f, [0, 120], [0, 1], clamp);
  const video = (
    <AbsoluteFill style={{ transform: `scale(${scale * settle * drift})`, transformOrigin: layout === "face" ? "540px 1300px" : "540px 900px" }}>
      {clips.map((c) => (
        <Sequence key={c.from} from={c.from} durationInFrames={c.frames} layout="none">
          <OffthreadVideo muted src={media + (proxy ?? "media/source.mp4")} trimBefore={c.src} style={{ width: 1080, height: 1920 }} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
  if (layout === "face") return video;
  return (
    <div style={{ position: "absolute", ...BOX, borderRadius: 36, overflow: "hidden", outline: `6px solid ${style.colors.accent}`, translate: `0 ${(1 - pop(f, 0, style)) * 60}px` }}>
      <div style={{ position: "absolute", left: -BOX.left, top: -640, width: 1080, height: 1920 }}>{video}</div>
    </div>
  );
};

const Voice: FC<BeatProps> = ({ clips, media, proxy }) => (
  <>
    {clips.map((c) => (
      <Sequence key={c.from} from={c.from} durationInFrames={c.frames} layout="none">
        <Audio
          src={media + (proxy ?? "media/voice.wav")}
          trimBefore={c.src}
          volume={(f) => (c.fadeIn && f === 0 ? 0.4 : c.fadeOut && f >= c.frames - 1 ? 0.4 : 1)}
        />
      </Sequence>
    ))}
  </>
);

const Captions: FC<BeatProps> = ({ words, layout, style }) => {
  const f = useCurrentFrame();
  const chunks: (typeof words)[] = [[]];
  words.forEach((w, i) => {
    const current = chunks[chunks.length - 1];
    current.push(w);
    const next = words[i + 1];
    if (next && (current.length >= style.captions.words || /[,.?!:;]$/.test(w.w) || next.s - w.e > 0.25)) chunks.push([]);
  });
  const chunk = chunks.filter((c) => c.length && c[0].s * FPS - 1 <= f).pop();
  if (!chunk) return null;
  const clean = chunk.map((w) => w.w.replace(/[,.;:]$/, ""));
  const key = clean.reduce((best, w, i) => (w.length > clean[best].length ? i : best), 0);
  const s = pop(f, Math.round(chunk[0].s * FPS) - 1, style);
  return (
    <div style={{ position: "absolute", top: style.captions.y[layout], left: 60, right: 60, textAlign: "center", transform: `scale(${mix(0.88, 1, s)})` }}>
      <span style={{ display: "inline-block", background: style.colors.ink, color: style.colors.paper, fontFamily: style.fonts.body, fontWeight: 900, fontSize: style.captions.size, lineHeight: 1.12, padding: "10px 26px 14px", borderRadius: 14 }}>
        {clean.map((w, i) => (
          <span key={i} style={{ color: i === key && w.length > 3 ? style.colors.accent : undefined }}>
            {w}
            {i < clean.length - 1 ? " " : ""}
          </span>
        ))}
      </span>
    </div>
  );
};

const shadow = "0 3px 14px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.9)";

const Hud: FC<BeatProps> = ({ checklist, clock, frames, layout, style }) => {
  const f = useCurrentFrame();
  const t = ((clock ?? 0) + f) / FPS;
  const now = checklist ? mix(checklist.before, checklist.after, interpolate(f, [frames - 12, frames - 4], [0, 1], clamp)) : 0;
  const active = checklist ? Math.min(checklist.before, checklist.items.length - 1) : 0;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 236, display: "flex", alignItems: "flex-start", gap: 40, textShadow: layout === "face" ? shadow : undefined }}>
      <div style={{ flex: 1 }}>
        {checklist ? (
          <>
            <div style={{ display: "flex", gap: 8 }}>
              {checklist.items.map((item, i) => (
                <div key={item} style={{ flex: 1, height: 14, borderRadius: 4, overflow: "hidden", background: `color-mix(in srgb, ${style.colors.paper} 30%, transparent)` }}>
                  <div style={{ height: "100%", width: `${100 * Math.min(1, Math.max(0, now - i))}%`, background: style.colors.accent }} />
                </div>
              ))}
            </div>
            <div style={{ marginTop: 14, fontFamily: style.fonts.body, fontWeight: 900, fontSize: 38, color: style.colors.paper }}>
              {active + 1}. {checklist.items[active]}
            </div>
          </>
        ) : null}
      </div>
      {clock === null ? null : (
        <div style={{ background: "#0B0705", color: style.colors.alert, borderRadius: 12, padding: "6px 18px", fontFamily: "Consolas, 'DejaVu Sans Mono', monospace", fontWeight: 700, fontSize: 52, textShadow: "none" }}>
          {String(Math.floor(t / 60)).padStart(2, "0")}:{String(Math.floor(t % 60)).padStart(2, "0")}.{Math.floor((t * 10) % 10)}
        </div>
      )}
    </div>
  );
};

export const Beat: FC<BeatProps> = (given) => {
  const field = given.layout === "face" ? undefined : given.style.fields?.[given.field ?? "paper"];
  const p = field ? { ...given, style: { ...given.style, colors: { ...given.style.colors, ...field } } } : given;
  const f = useCurrentFrame();
  const { colors } = p.style;
  const Visual = p.visual ? visuals[p.visual.type] : null;
  const area = p.layout === "face" ? { top: 330, height: 250 } : p.layout === "mix" ? { top: 370, height: 810 } : { top: 370, height: p.captions ? 1060 : 1160 };
  const head = p.title ? 170 : 0;
  // On a face shot graphics stay in the strip above the head, so they are drawn at half size.
  const scale = p.layout === "face" ? 0.5 : 1;
  return (
    <AbsoluteFill style={{ background: colors.ink, overflow: "hidden" }}>
      {p.layout === "face" || field ? null : <AbsoluteFill style={{ backgroundImage: `url(${staticFile("grain.png")})`, opacity: 0.6 }} />}
      {p.layout === "full" ? null : <Footage {...p} />}
      <Voice {...p} />
      {p.title ? (
        <Display style={p.style} size={fit(p.title.replaceAll(" ", "_"), 960, 130)} css={{ position: "absolute", top: area.top, left: 60, right: 60, textShadow: p.layout === "face" ? shadow : undefined, whiteSpace: "nowrap", transform: `scale(${mix(1.25, 1, pop(f, 0, p.style))})` }}>
          {p.title}
        </Display>
      ) : null}
      {Visual && p.visual ? (
        <div style={{ position: "absolute", left: 60, right: 60, top: area.top + head, height: (area.height - head) / scale, display: "grid", placeItems: "center", transform: `scale(${scale})`, transformOrigin: "50% 0" }}>
          <Visual props={p.visual.props ?? {}} cues={p.visual.cues} f={f} frames={p.frames} style={p.style} media={p.media} words={p.words} />
        </div>
      ) : null}
      <Hud {...p} />
      {p.captions ? <Captions {...p} /> : null}
      {p.sfx.map((s, i) => (
        <Sequence key={i} from={Math.min(s.at, p.frames - 1)} layout="none">
          <Audio src={staticFile(`sfx/${s.name}.wav`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
