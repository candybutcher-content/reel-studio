import type { CSSProperties, FC, ReactNode } from "react";
import { spring } from "remotion";

export const FPS = 30;
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export type Layout = "face" | "mix" | "full";
export type Style = {
  colors: { ink: string; paper: string; accent: string; accentLight: string; alert: string; card: string };
  // Colour sets for graphic beats. A beat picks one by name, and it replaces the colours above.
  fields?: Record<string, Partial<Style["colors"]>>;
  fonts: { display: string; body: string };
  captions: { size: number; words: number; y: Record<Layout, number> };
  motion: { damping: number; stiffness: number };
};
export type Word = { w: string; s: number; e: number };
export type Clip = { from: number; frames: number; src: number; fadeIn: boolean; fadeOut: boolean };
export type BeatProps = {
  media: string;
  // One small file with both picture and voice, used by the live preview.
  proxy?: string;
  frames: number;
  clips: Clip[];
  words: Word[];
  layout: Layout;
  zoom: number;
  title: string;
  field: string | null;
  captions: boolean;
  visual: { type: string; props?: Record<string, unknown>; cues: number[] } | null;
  sfx: { name: string; at: number; volume: number }[];
  // Where the footage sits: the point "from" of the frame lands on "to". "head" is the top of the hair on screen.
  aim: { from: [number, number]; to: [number, number]; scale: number; head: number } | null;
  track: string | null;
  // Face boxes in footage pixels, one for every third frame of the beat.
  faces: [number, number, number, number][];
  person: "behind" | "silhouette" | "cutout" | null;
  // Folder with the cut out frames.
  cutout: string | null;
  checklist: { items: string[]; before: number; after: number } | null;
  clock: number | null;
  style: Style;
};
export type VisualProps<P> = { props: P; cues: number[]; f: number; frames: number; style: Style; media: string; words: Word[]; height: number };

export const pop = (f: number, at: number, style: Style) =>
  spring({ frame: f - at, fps: FPS, config: { ...style.motion, mass: 0.6 } });
export const typed = (f: number, at: number, text: string, perSecond = 26) =>
  text.slice(0, Math.max(0, Math.floor(((f - at) / FPS) * perSecond)));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;

export const Display: FC<{ style: Style; size: number; color?: string; css?: CSSProperties; children: ReactNode }> = ({ style, size, color, css, children }) => (
  <div style={{ fontFamily: style.fonts.display, fontSize: size, lineHeight: 1, letterSpacing: "0.02em", color: color ?? style.colors.paper, textAlign: "center", ...css }}>
    {children}
  </div>
);
// Picks a size that keeps the longest word of a headline inside the given width.
export const fit = (text: string, width: number, max: number) =>
  Math.min(max, Math.floor(width / (Math.max(...text.split(/\s+/).map((w) => w.length), 1) * 0.5)));
