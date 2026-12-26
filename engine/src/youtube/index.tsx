import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Frames, FrameThumb, framesMeta} from './Frames';

registerRoot(() => (
  <>
    <Composition id="Frames" component={Frames} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{beats: [], deadline: '02:20'}} calculateMetadata={framesMeta} />
    <Composition id="FrameThumb" component={FrameThumb} width={1920} height={1080} fps={30} durationInFrames={1} />
  </>
));
