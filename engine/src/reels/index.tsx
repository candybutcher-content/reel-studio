import { Composition, Still, continueRender, delayRender, registerRoot, staticFile } from "remotion";
import { Cover, type CoverProps } from "./Cover";
import { Reel } from "./Reel1";
import { Reel2 } from "./Reel2";
import { Cover5, Reel5 } from "./Reel5";
import reel5 from "./reel5.json";
import timeline1 from "./timeline_reel1.json";
import timeline2 from "./timeline_reel2.json";

const fonts = [
  ["Tanker", "fonts/Tanker-Regular.woff2", "400"],
  ["Satoshi", "fonts/Satoshi-Bold.woff2", "700"],
  ["Satoshi", "fonts/Satoshi-Black.woff2", "900"],
] as const;

const handle = delayRender("fonts");
Promise.all(
  fonts.map(([family, path, weight]) =>
    new FontFace(family, `url(${staticFile(path)})`, { weight }).load().then((f) => document.fonts.add(f)),
  ),
).then(() => continueRender(handle));

const cover: CoverProps = {
  frame: 140,
  lines: [
    { text: "CLAUDE", color: "ink" },
    { text: "CLAUDE CODE", color: "paper" },
    { text: "CLAUDE DUET", color: "ink" },
  ],
  tag: "What's the difference?",
  personY: 250,
};
const size = { width: 1080, height: 1920, fps: 30 };

registerRoot(() => (
  <>
    <Composition id="Reel1" component={Reel} durationInFrames={timeline1.frames} {...size} />
    <Composition id="Reel2" component={Reel2} durationInFrames={timeline2.frames} {...size} />
    <Composition id="Reel5" component={Reel5} durationInFrames={reel5.frames} {...size} />
    <Still id="Cover2" component={Cover} defaultProps={cover} width={1080} height={1920} />
    <Still id="Cover5" component={Cover5} width={1080} height={1920} />
  </>
));
