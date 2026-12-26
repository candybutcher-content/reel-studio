import {Easing, interpolate, spring} from 'remotion';
import {loadFont as loadAnton} from '@remotion/google-fonts/Anton';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';

export const anton = loadAnton('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;
export const inter = loadInter('normal', {weights: ['600', '800'], subsets: ['latin']}).fontFamily;

export const FPS = 30;
export const CREAM = '#f3e6c8';
export const GOLD = '#ffc933';
export const RED = '#e8472b';
export const INK = '#120e10';

export const ramp = (t: number, a: number, b: number, easing: (n: number) => number = Easing.linear) =>
  interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing});
export const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
export const pop = (frame: number, at: number) =>
  spring({frame: frame - at * FPS, fps: FPS, config: {damping: 12, stiffness: 180}});
