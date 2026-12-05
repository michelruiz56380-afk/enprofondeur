import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { Backdrop, C, ChapterText, Em, mono, sampleDensity, tw, inOut } from "../theme";

const N = 2200;
// franges d'interférence (cos²) sous une enveloppe de diffraction
const pdf = (y: number) => Math.pow(Math.cos(y * 5.5 * Math.PI * 0.5), 2) * Math.exp(-(y * y) / 0.4);
const HITS = sampleDensity(N, pdf, "slit");
const JIT = HITS.map((_, i) => random(`jx-${i}`) * 2 - 1);

const SRC = { x: 990, y: 540 };
const BAR = 1260;
const SCR = 1690;
const H = 330; // demi-hauteur de l'écran
const SLITS = [490, 590];

export const DoubleSlit: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const out = dur - 16;
  const SLOW = 8; // premiers électrons, un par un
  const slowEnd = 30 + SLOW * 11;
  const count = f < slowEnd ? Math.max(0, Math.floor((f - 30) / 11) + 1) * (f >= 30 ? 1 : 0)
    : Math.floor(SLOW + (N - SLOW) * Math.pow(tw(f, [slowEnd, dur - 40], [0, 1], (t) => t), 2.2));
  const vis = tw(f, [8, 30], [0, 1]) * tw(f, [out, out + 12], [1, 0]);

  // électrons en vol (phase lente seulement)
  const flights: React.ReactNode[] = [];
  for (let i = 0; i < SLOW; i++) {
    const t0 = 30 + i * 11 - 18;
    const t = (f - t0) / 18;
    if (t < 0 || t > 1) continue;
    const ty = 540 + HITS[i] * H;
    if (t < 0.5) {
      const u = t / 0.5;
      flights.push(<circle key={`e${i}`} cx={SRC.x + (BAR - SRC.x) * u} cy={SRC.y} r={7} fill={C.cyan} />);
    } else {
      const u = (t - 0.5) / 0.5;
      // derrière les fentes : onde (arcs) puis point
      [0, 1].forEach((s) =>
        flights.push(<circle key={`w${i}${s}`} cx={BAR} cy={SLITS[s]} r={u * (SCR - BAR)} fill="none" stroke={C.cyan} strokeOpacity={0.35 * (1 - u)} strokeWidth={2} />),
      );
    }
    void ty;
  }

  const dots: React.ReactNode[] = [];
  for (let i = 0; i < Math.min(count, N); i++) {
    const age = i < SLOW ? f - (30 + i * 11) : 99;
    const flash = age < 10 ? 1 + (10 - age) / 3 : 1;
    dots.push(
      <circle key={i} cx={SCR + JIT[i] * 22} cy={540 + HITS[i] * H} r={2.6 * flash} fill={i < SLOW ? C.orange : C.cyan} opacity={i < SLOW ? 1 : 0.75} />,
    );
  }

  // profil d'intensité (apparait à la fin)
  const prof = tw(f, [dur - 70, dur - 30], [0, 1]);
  const profPts: string[] = [];
  for (let k = -100; k <= 100; k++) {
    const y = k / 100;
    profPts.push(`${SCR + 50 + pdf(y) * 110 * prof},${540 + y * H}`);
  }

  return (
    <AbsoluteFill>
      <Backdrop hue={C.cyan} />
      <ChapterText
        num="02"
        kicker="Dualité onde-particule"
        title={[<>Un par un, ils</>, <>dessinent des <Em>franges</Em>.</>]}
        body="Chaque électron arrive en un point, comme une bille. Ensemble, ils se répartissent comme une onde."
        out={out}
      />
      <svg width={1920} height={1080} style={{ position: "absolute", opacity: vis }}>
        {/* source */}
        <rect x={SRC.x - 40} y={SRC.y - 22} width={40} height={44} rx={6} fill="none" stroke={C.ink} strokeOpacity={0.5} strokeWidth={2} />
        <line x1={SRC.x} y1={SRC.y} x2={BAR} y2={SRC.y} stroke={C.cyan} strokeOpacity={0.12} strokeDasharray="3 9" strokeWidth={2} />
        {/* barrière à deux fentes */}
        {[[540 - H - 40, SLITS[0] - 14], [SLITS[0] + 14, SLITS[1] - 14], [SLITS[1] + 14, 540 + H + 40]].map(([a, b], k) => (
          <rect key={k} x={BAR - 5} y={a} width={10} height={b - a} fill={C.ink} opacity={0.8} />
        ))}
        {/* écran */}
        <rect x={SCR - 30} y={540 - H - 20} width={60} height={2 * H + 40} fill={C.ink} opacity={0.04} stroke={C.faint} />
        {flights}
        {dots}
        <polyline points={profPts.join(" ")} fill="none" stroke={C.cyan} strokeWidth={2.5} opacity={prof} />
        <text x={SCR + 100} y={540 + H + 70} textAnchor="end" fill={C.dim} fontFamily={mono} fontSize={22} letterSpacing="0.12em">
          ÉLECTRONS <tspan fill={C.cyan} fontSize={30}>{String(Math.min(count, N)).padStart(4, "0")}</tspan>
        </text>
        <text x={BAR - 40} y={540 - H - 60} fill={C.dim} fontFamily={mono} fontSize={20} letterSpacing="0.12em">2 FENTES</text>
        <text x={SRC.x - 60} y={SRC.y + 70} fill={C.dim} fontFamily={mono} fontSize={20} letterSpacing="0.12em">SOURCE</text>
      </svg>
    </AbsoluteFill>
  );
};
void inOut;
