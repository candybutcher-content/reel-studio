import type { FC, ReactNode } from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Display, FPS, clamp, fit, mix, pop, type BeatProps } from "./kit";
import { visuals } from "./visuals";

// Instagram covers everything below y 1500, so only the shoulders go there.
const BOX = { left: 200, top: 1040, width: 680, height: 820 };

// Moves the footage, and everything drawn on it, as one piece.
const Shot: FC<BeatProps & { children: ReactNode }> = ({ clips, layout, zoom, aim, children }) => {
  const f = useCurrentFrame();
  const at = clips.reduce((n, c, i) => (c.from <= f ? i : n), 0);
  // Jump cuts inside a beat are hidden by alternating tight and wide framing.
  const cut = layout === "face" ? (at % 2) * 0.14 : 0;
  const settle = 1 + 0.05 * interpolate(f - (clips[at]?.from ?? 0), [0, 7], [1, 0], clamp);
  const drift = 1 + 0.03 * interpolate(f, [0, 120], [0, 1], clamp);
  // Without a tracked face, shots zoom from about where a chin is, so it does not slide under the captions.
  const { from, to, scale } = aim ?? (layout === "face" ? { from: [540, 1300], to: [540, 1300], scale: zoom } : { from: [540, 900], to: [540, 900], scale: 0.75 });
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, transformOrigin: "0 0", transform: `translate(${to[0]}px, ${to[1]}px) scale(${(scale + cut) * settle * drift}) translate(${-from[0]}px, ${-from[1]}px)` }}>
      {children}
    </div>
  );
};

const Tracker: FC<BeatProps> = ({ faces, track, style }) => {
  const f = useCurrentFrame();
  const i = Math.min(Math.floor(f / 3), faces.length - 1);
  if (!track || i < 0) return null;
  const next = faces[Math.min(i + 1, faces.length - 1)];
  const [x, y, w, h] = faces[i].map((v, k) => mix(v, next[k], Math.min(1, f / 3 - i)));
  const grow = mix(1.35, 1, pop(f, 2, style)), size = Math.max(w, h) * 1.25 * grow, arm = 58;
  return (
    <div style={{ position: "absolute", left: x + w / 2 - size / 2, top: y + h * 0.42 - size / 2, width: size, height: size }}>
      <svg width={size} height={size} style={{ position: "absolute", overflow: "visible" }}>
        <path d={[[0, 0, 1, 1], [size, 0, -1, 1], [0, size, 1, -1], [size, size, -1, -1]].map(([a, b, p, q]) => `M${a + arm * p} ${b}H${a}V${b + arm * q}`).join("")} fill="none" stroke={style.colors.accent} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
      </svg>
      <span style={{ position: "absolute", left: 0, bottom: "100%", marginBottom: 18, padding: "6px 18px 10px", background: style.colors.accent, color: style.colors.paper, fontFamily: style.fonts.body, fontWeight: 900, fontSize: 40, whiteSpace: "nowrap" }}>{track}</span>
    </div>
  );
};

const Footage: FC<BeatProps> = (p) => {
  const f = useCurrentFrame();
  const { clips, media, proxy, layout, style } = p;
  const video = (
    <Shot {...p}>
      {clips.map((c) => (
        <Sequence key={c.from} from={c.from} durationInFrames={c.frames} layout="none">
          <OffthreadVideo muted src={media + (proxy ?? "media/source.mp4")} trimBefore={c.src} style={{ position: "absolute", width: 1080, height: 1920 }} />
        </Sequence>
      ))}
      <Tracker {...p} />
    </Shot>
  );
  if (layout === "face") return video;
  return (
    <div style={{ position: "absolute", ...BOX, borderRadius: 36, overflow: "hidden", outline: `6px solid ${style.colors.accent}`, translate: `0 ${(1 - pop(f, 0, style)) * 60}px` }}>
      <div style={{ position: "absolute", left: -BOX.left, top: -640, width: 1080, height: 1920 }}>{video}</div>
    </div>
  );
};

const Person: FC<BeatProps> = (p) => {
  const f = useCurrentFrame();
  const clip = p.clips.filter((c) => c.from <= f).pop();
  if (!clip) return null;
  const n = clip.src + Math.min(f - clip.from, clip.frames - 1);
  return (
    <Shot {...p}>
      <Img src={`${p.media}build/person/${p.cutout}/${String(n).padStart(5, "0")}.webp`} style={{ position: "absolute", width: 1080, height: 1920, filter: p.person === "silhouette" ? "brightness(0)" : undefined }} />
    </Shot>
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
  // One line only: a second line would cover the face box or leave the safe area.
  const size = Math.min(style.captions.size, 780 / (clean.join(" ").length * 0.56));
  return (
    <div style={{ position: "absolute", top: style.captions.y[layout], left: 150, right: 150, textAlign: "center", transform: `scale(${mix(0.88, 1, s)})` }}>
      <span style={{ display: "inline-block", background: style.colors.ink, color: style.colors.paper, fontFamily: style.fonts.body, fontWeight: 900, fontSize: size, lineHeight: 1.12, whiteSpace: "nowrap", padding: "10px 26px 14px", borderRadius: 14 }}>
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

// The live preview has no cutouts, so it keeps the room and draws the graphic in front.
const solid = (p: BeatProps) => !!p.cutout && !p.proxy;
const hidesRoom = (p: BeatProps) => solid(p) && p.person !== "behind";

export const Beat: FC<BeatProps> = (given) => {
  const field = given.layout === "face" && !hidesRoom(given) ? undefined : given.style.fields?.[given.field ?? "paper"];
  const p = field ? { ...given, style: { ...given.style, colors: { ...given.style.colors, ...field } } } : given;
  const f = useCurrentFrame();
  const { colors } = p.style;
  const Visual = p.visual ? visuals[p.visual.type] : null;
  // Above the head: below Instagram's top bar and the progress bar. Words behind the head reach a little below the top of the hair.
  const top = p.checklist || p.clock !== null ? 350 : 230;
  const hair = p.aim?.head ?? 640;
  const back = p.person ? { top, height: Math.max(210, hair + 85 - top) } : null;
  const area = back ?? (p.layout === "face" ? { top, height: Math.min(330, Math.max(150, hair - 20 - top)) } : p.layout === "mix" ? { top: 370, height: 535 } : { top: 370, height: p.captions ? 1005 : 1130 });
  const head = p.title ? 170 : 0;
  // On a face shot graphics stay in the strip above the head, so they are drawn at half size. The strip above the face box is short too.
  const scale = back ? 1 : { face: 0.5, mix: 0.8, full: 1 }[p.layout];
  return (
    <AbsoluteFill style={{ background: colors.ink, overflow: "hidden" }}>
      {p.layout === "face" || field ? null : <AbsoluteFill style={{ backgroundImage: `url(${staticFile("grain.png")})`, opacity: 0.6 }} />}
      {p.layout === "full" || hidesRoom(p) ? null : <Footage {...p} />}
      <Voice {...p} />
      {p.title ? (
        <Display style={p.style} size={fit(p.title.replaceAll(" ", "_"), 960, 130)} css={{ position: "absolute", top: area.top, left: 60, right: 60, textShadow: p.layout === "face" ? shadow : undefined, whiteSpace: "nowrap", transform: `scale(${mix(1.25, 1, pop(f, 0, p.style))})` }}>
          {p.title}
        </Display>
      ) : null}
      {Visual && p.visual ? (
        <div style={{ position: "absolute", left: 60, right: 60, top: area.top + head, height: (area.height - head) / scale, display: "grid", placeItems: back ? "end center" : "center", transform: `scale(${scale})`, transformOrigin: "50% 0" }}>
          <Visual props={p.visual.props ?? {}} cues={p.visual.cues} f={f} frames={p.frames} style={p.style} media={p.media} words={p.words} height={(area.height - head) / scale} />
        </div>
      ) : null}
      {solid(p) ? <Person {...p} /> : null}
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
