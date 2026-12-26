import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import { existsSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const spec = JSON.parse(readFileSync(process.argv[2], "utf8"));
const serveUrl = join(here, ".bundle");
const keyFile = join(serveUrl, "key.txt");

if (!existsSync(keyFile) || readFileSync(keyFile, "utf8") !== spec.bundleKey) {
  rmSync(serveUrl, { recursive: true, force: true });
  await bundle({ entryPoint: join(here, "src/editor/index.ts"), outDir: serveUrl, publicDir: join(here, "public") });
  writeFileSync(keyFile, spec.bundleKey);
}

const browser = await openBrowser("chrome");
try {
  for (const [i, job] of spec.jobs.entries()) {
    if (existsSync(job.out)) continue;
    const started = Date.now();
    const inputProps = { ...job.props, media: spec.media };
    const composition = await selectComposition({ serveUrl, id: "Beat", inputProps, puppeteerInstance: browser });
    // Rendered under a temporary name so an interrupted beat is never taken for a finished one.
    const part = job.out.replace(/\.(\w+)$/, ".part.$1");
    const common = { composition, serveUrl, inputProps, puppeteerInstance: browser };
    if (spec.kind === "still") {
      await renderStill({ ...common, output: part, frame: Math.floor(job.props.frames * 0.6), imageFormat: "jpeg", jpegQuality: 80, scale: 0.5 });
    } else {
      await renderMedia({
        ...common, outputLocation: part, codec: "h264-mkv", audioCodec: "pcm-16", crf: 17, enforceAudioTrack: true,
        concurrency: Number(process.env.REEL_CONCURRENCY ?? 2),
        onProgress: ({ renderedFrames }) => console.log(`alive ${renderedFrames}`),
      });
    }
    renameSync(part, job.out);
    console.log(`${i + 1}/${spec.jobs.length} ${job.id} ${((Date.now() - started) / 1000).toFixed(1)} s`);
  }
} finally {
  await browser.close({ silent: true });
}
