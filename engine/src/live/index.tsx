import { Player, type PlayerRef } from "@remotion/player";
import { createRef, type FC } from "react";
import { createRoot } from "react-dom/client";
import { AbsoluteFill, Sequence, staticFile } from "remotion";
import { Beat } from "../editor/Beat";
import { FONTS } from "../editor/fonts";
import { FPS, type BeatProps } from "../editor/kit";

type Job = { id: string; from: number; frames: number; props: Omit<BeatProps, "media"> };

(window as unknown as { remotion_staticBase: string }).remotion_staticBase = "/engine";
for (const [family, path, weight] of FONTS) {
  // Font files are not in the repo; without them the style's fallback fonts are used.
  new FontFace(family, `url(${staticFile(path)})`, { weight }).load().then((f) => document.fonts.add(f), () => {});
}

const Reel: FC<{ jobs: Job[] }> = ({ jobs }) => (
  <AbsoluteFill>
    {jobs.map((j) => (
      <Sequence key={j.id} from={j.from} durationInFrames={j.frames} premountFor={FPS}>
        <Beat {...j.props} media="/media/" proxy="media/preview.mp4" />
      </Sequence>
    ))}
  </AbsoluteFill>
);

export const mount = (el: HTMLElement) => {
  const root = createRoot(el);
  const player = createRef<PlayerRef>();
  let last = 0;
  return {
    update(jobs: Job[], total: number) {
      last = total - 1;
      root.render(
        <Player ref={player} component={Reel} inputProps={{ jobs }} durationInFrames={total} fps={FPS} compositionWidth={1080} compositionHeight={1920}
          numberOfSharedAudioTags={0} clickToPlay={false} spaceKeyToPlayOrPause={false} acknowledgeRemotionLicense style={{ width: "100%", height: "100%" }} />,
      );
    },
    frame: () => player.current?.getCurrentFrame() ?? 0,
    playing: () => player.current?.isPlaying() ?? false,
    seek: (f: number) => player.current?.seekTo(Math.max(0, Math.min(last, Math.round(f)))),
    play: () => player.current?.play(),
    pause: () => player.current?.pause(),
    unmount: () => root.unmount(),
  };
};
