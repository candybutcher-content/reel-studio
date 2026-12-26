import type { FC } from "react";
import type { VisualProps } from "./kit";

declare const require: { context: (dir: string, deep: boolean, match: RegExp) => ((key: string) => { default: FC<VisualProps<never>> }) & { keys: () => string[] } };
const modules = require.context("../visuals", false, /\.tsx$/);
// preview.mjs swaps this file for a generated one with the same export, because esbuild has no require.context.
export const visuals = Object.fromEntries(modules.keys().map((k) => [k.slice(2, -4), modules(k).default as FC<VisualProps<unknown>>]));
