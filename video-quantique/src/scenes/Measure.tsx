import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { Backdrop, C, ChapterText, Em, mono, sampleDensity, tw, inOut } from "../theme";

const X0 = 980, X1 = 1800, BASE = 760, AMP = 380;
const g = (x: number, m: number, s: number) => Math.exp(-((x - m) ** 2) / (2 * s * s));
const before = (x: number, ph: number) => 0.95 * g(x, -0.42 + 0.03 * Math.sin(ph), 0.17) + 0.75 * g(x, 0.38 + 0.03 * Math.cos(ph), 0.2);
const XM = 0.4; // résultat de la mesure
const after = (x: number) => g(x, XM, 0.025);
const PTS = sampleDensity(160, (x) => before(x, 0), "cloud");

export const Measure: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const out = dur - 16;
  const M = Math.round(dur * 0.55);
  const k = tw(f, [M, M + 14], [0, 1], inOut);
  const flash = tw(f, [M - 2, M + 2, M + 24], [0, 1, 0]);
  const vis = tw(f, [8, 30], [0, 1]) * tw(f, [out, out + 12], [1, 0]);
  const draw = tw(f, [12, 60], [0, 1]);
  const ph = f * 0.08;
  const sx = (x: number) => X0 + ((x + 1) / 2) * (X1 - X0);
  const curve: string[] = [];
  for (let i = 0; i <= 240 * draw; i++) {
    const x = -1 + (2 * i) / 240;
    const y = (1 - k) * before(x, ph) * 0.62 + k * after(x);
    curve.push(`${sx(x)},${BASE - y * AMP}`);
  }
  const area = curve.length ? `M${sx(-1)},${BASE} L${curve.join(" L")} L${curve[curve.length - 1].split(",")[0]},${BASE} Z` : "";
  return (
    <AbsoluteFill>
      <Backdrop hue={k > 0.5 ? C.orange : C.violet} />
      <ChapterText
        num="03"
        kicker="Superposition & mesure"
        title={[<>On ne prédit que</>, <>des <Em>probabilités</Em>.</>]}
        body="Avant la mesure : une onde de probabilités. La mesure, elle, donne un seul résultat."
        out={out}
      />
      <svg width={1920} height={1080} style={{ position: "absolute", opacity: vis }}>
        <defs>
          <linearGradient id="fillg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={k > 0.5 ? C.orange : C.cyan} stopOpacity="0.45" />
            <stop offset="1" stopColor={k > 0.5 ? C.orange : C.cyan} stopOpacity="0" />
          </linearGradient>
        </defs>
        <line x1={X0} y1={BASE} x2={X1} y2={BASE} stroke={C.dim} strokeWidth={1.5} />
        <path d={area} fill="url(#fillg)" />
        <polyline points={curve.join(" ")} fill="none" stroke={k > 0.5 ? C.orange : C.cyan} strokeWidth={3.5} />
        {PTS.map((x, i) => {
          const jx = x + 0.02 * Math.sin(f * 0.3 + i);
          const cx = sx(jx * (1 - k) + XM * k);
          const cy = BASE - 30 - random(`cy${i}`) * 120 * (1 - k) - 6 * Math.sin(f * 0.25 + i * 1.7) * (1 - k);
          return <circle key={i} cx={cx} cy={cy} r={3 + 5 * k * (i === 0 ? 1 : 0)} fill={k > 0.5 ? C.orange : C.ink} opacity={(0.55 * (1 - k)) + (i === 0 ? k : 0)} />;
        })}
        {/* faisceau de mesure */}
        <rect x={sx(XM) - 3} y={120} width={6} height={BASE - 120} fill={C.orange} opacity={flash} />
        <g opacity={tw(f, [M, M + 10], [0, 1])}>
          <circle cx={sx(XM)} cy={BASE - AMP - 40} r={18} fill="none" stroke={C.orange} strokeWidth={2} />
          <text x={sx(XM) + 34} y={BASE - AMP - 32} fill={C.orange} fontFamily={mono} fontSize={24} letterSpacing="0.16em">MESURE</text>
        </g>
        <text x={X0} y={BASE + 50} fill={C.dim} fontFamily={mono} fontSize={22} letterSpacing="0.12em">
          {k < 0.5 ? "|ψ|²  ·  PROBABILITÉ DE PRÉSENCE" : "RÉSULTAT  ·  UNE SEULE POSITION"}
        </text>
      </svg>
    </AbsoluteFill>
  );
};
