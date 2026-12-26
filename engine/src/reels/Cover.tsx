import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { CLAY, INK, PAPER } from "./theme";

export type CoverProps = {
  frame: number;
  lines: { text: string; color: "ink" | "paper" }[];
  tag: string;
  personY: number;
};

const measure = document.createElement("canvas").getContext("2d") as CanvasRenderingContext2D;
const fitted = (text: string, max: number) => {
  measure.font = "400 100px Tanker";
  return Math.min(max, Math.floor((960 / (measure.measureText(text).width + text.length * 1.5)) * 100));
};

export const Cover: React.FC<CoverProps> = ({ frame, lines, tag, personY }) => (
  <AbsoluteFill style={{ background: CLAY, overflow: "hidden" }}>
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(118deg, rgba(255,214,170,0.18) 0%, rgba(255,214,170,0) 52%, rgba(20,8,2,0.26) 100%)",
      }}
    />
    <AbsoluteFill style={{ backgroundImage: `url(${staticFile("grain.png")})` }} />
    <div style={{ position: "absolute", top: 310, left: 60, right: 60, textAlign: "center" }}>
      {lines.map((l) => (
        <div
          key={l.text}
          style={{
            fontFamily: "Tanker",
            fontSize: fitted(l.text, 200),
            lineHeight: 1.02,
            letterSpacing: "0.015em",
            whiteSpace: "nowrap",
            color: l.color === "ink" ? INK : PAPER,
          }}
        >
          {l.text}
        </div>
      ))}
    </div>
    <Img
      src={staticFile(`person/${String(frame).padStart(5, "0")}.webp`)}
      style={{ position: "absolute", left: 0, top: personY, width: 1080, height: 1920 }}
    />
    <div style={{ position: "absolute", top: 1470, left: 0, right: 0, textAlign: "center" }}>
      <span
        style={{
          display: "inline-block",
          background: PAPER,
          color: INK,
          fontFamily: "Satoshi",
          fontWeight: 900,
          fontSize: 76,
          lineHeight: 1.1,
          padding: "16px 34px 20px",
          borderRadius: 18,
          transform: "rotate(-2deg)",
          boxShadow: "0 14px 40px rgba(58,21,8,0.35)",
        }}
      >
        {tag}
      </span>
    </div>
  </AbsoluteFill>
);
