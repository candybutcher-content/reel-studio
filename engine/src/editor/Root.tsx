import type { FC } from "react";
import { Composition, continueRender, delayRender, getStaticFiles } from "remotion";
import { Beat } from "./Beat";
import { FPS, type BeatProps } from "./kit";

const FONTS = [
  ["Tanker", "fonts/Tanker-Regular.woff2", "400"],
  ["Satoshi", "fonts/Satoshi-Bold.woff2", "700"],
  ["Satoshi", "fonts/Satoshi-Black.woff2", "900"],
] as const;

const handle = delayRender("fonts");
const files = getStaticFiles();
Promise.all(
  FONTS.map(async ([family, path, weight]) => {
    const file = files.find((f) => f.name === path);
    // Font files are not in the repo; without them the style's fallback fonts are used.
    if (file) document.fonts.add(await new FontFace(family, `url(${file.src})`, { weight }).load());
  }),
).finally(() => continueRender(handle));

const empty: BeatProps = {
  media: "", frames: 30, clips: [], words: [], layout: "face", zoom: 1, title: "", visual: null, sfx: [], checklist: null, clock: null,
  style: {
    colors: { ink: "#17100B", paper: "#FBEFE3", accent: "#D97757", accentLight: "#F2A98A", alert: "#FF3B30" },
    fonts: { display: "Tanker", body: "Satoshi" },
    captions: { size: 66, words: 3, y: { face: 1290, mix: 1215, full: 1480 } },
    motion: { damping: 15, stiffness: 220 },
  },
};

export const Root: FC = () => (
  <Composition
    id="Beat"
    component={Beat}
    defaultProps={empty}
    calculateMetadata={({ props }) => ({ durationInFrames: props.frames })}
    fps={FPS}
    width={1080}
    height={1920}
  />
);
