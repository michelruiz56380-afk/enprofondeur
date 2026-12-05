import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Backdrop, C, ChapterText, Em, mono, sans, serif, tw, inOut } from "../theme";

const X0 = 1000, X1 = 1790;
const Plot: React.FC<{ y: number; sigma: number; label: string; color: string }> = ({ y, sigma, label, color }) => {
  const pts: string[] = [];
  const h = Math.min(1, 0.11 / sigma) * 190;
  for (let i = 0; i <= 200; i++) {
    const x = -1 + i / 100;
    pts.push(`${X0 + ((x + 1) / 2) * (X1 - X0)},${y - h * Math.exp(-(x * x) / (2 * sigma * sigma))}`);
  }
  const cx = (X0 + X1) / 2;
  const half = sigma * ((X1 - X0) / 2);
  return (
    <g>
      <line x1={X0} y1={y} x2={X1} y2={y} stroke={C.dim} strokeWidth={1.5} />
      <path d={`M${X0},${y} L${pts.join(" L")} L${X1},${y} Z`} fill={color} opacity={0.14} />
      <polyline points={pts.join(" ")} fill="none" stroke={color} strokeWidth={3.5} />
      <line x1={cx - half} y1={y + 26} x2={cx + half} y2={y + 26} stroke={color} strokeWidth={2} />
      <line x1={cx - half} y1={y + 18} x2={cx - half} y2={y + 34} stroke={color} strokeWidth={2} />
      <line x1={cx + half} y1={y + 18} x2={cx + half} y2={y + 34} stroke={color} strokeWidth={2} />
      <text x={X0} y={y + 70} fill={C.dim} fontFamily={mono} fontSize={22} letterSpacing="0.14em">{label}</text>
    </g>
  );
};

export const Uncertainty: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const out = dur - 16;
  // la position se resserre, l'impulsion s'élargit : σx · σp = constante
  const sx = tw(f, [20, dur * 0.55, dur * 0.8], [0.45, 0.06, 0.12], inOut);
  const sp = 0.027 / sx;
  const vis = tw(f, [8, 30], [0, 1]) * tw(f, [out, out + 12], [1, 0]);
  return (
    <AbsoluteFill>
      <Backdrop />
      <ChapterText
        num="04"
        kicker="Incertitude"
        title={[<>Position nette,</>, <>vitesse <Em>floue</Em>.</>]}
        body="Ce n'est pas un défaut des instruments : c'est la nature ondulatoire de la matière."
        out={out}
      />
      <svg width={1920} height={1080} style={{ position: "absolute", opacity: vis }}>
        <Plot y={430} sigma={sx} label="POSITION  ·  Δx" color={C.cyan} />
        <Plot y={830} sigma={Math.min(sp, 0.6)} label="VITESSE (QUANTITÉ DE MOUVEMENT)  ·  Δp" color={C.violet} />
      </svg>
      <div
        style={{
          position: "absolute",
          right: 130,
          top: 150,
          fontFamily: sans,
          fontSize: 54,
          color: C.ink,
          opacity: tw(f, [dur * 0.35, dur * 0.35 + 20], [0, 1]) * vis,
          letterSpacing: "-0.01em",
        }}
      >
        Δx · Δp ≥ <span style={{ fontFamily: serif, fontStyle: "italic", fontSize: 64 }}>ħ</span>/2
      </div>
    </AbsoluteFill>
  );
};
