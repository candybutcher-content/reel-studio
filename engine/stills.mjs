import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import {mkdirSync, readFileSync} from 'node:fs';

const inputProps = JSON.parse(readFileSync('out/props.json', 'utf8'));
const serveUrl = await bundle({entryPoint: 'src/youtube/index.tsx'});
const composition = await selectComposition({serveUrl, id: 'Frames', inputProps});
mkdirSync('out/stills', {recursive: true});
let from = 0;
for (const [i, b] of inputProps.beats.entries()) {
  const frames = Math.max(1, Math.round(b.dur * 30));
  await renderStill({composition, serveUrl, inputProps, frame: from + Math.floor(frames * 0.6), output: `out/stills/${String(i).padStart(3, '0')}.png`, scale: 0.5});
  from += frames;
}
