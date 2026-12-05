import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Backdrop, C, ChapterText, Em, mono, tw, inOut } from "../theme";

const CX = 1290, CY = 540;
const LEVELS = [110, 200, 290];

export const Quanta: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const out = dur - 16;
  // l'électron saute 3 → 2 → 1
  const jumps = [Math.round(dur * 0.5), Math.round(dur * 0.7)];
  const radius =
    LEVELS[2] -
    tw(f, [jumps[0], jumps[0] + 6], [0, LEVELS[2] - LEVELS[1]], inOut) -
    tw(f, [jumps[1], jumps[1] + 6], [0, LEVELS[1] - LEVELS[0]], inOut);
  const ang = f * 0.045;
  const ex = CX + radius * Math.cos(ang);
  const ey = CY + radius * Math.sin(ang) * 0.999;
  const visIn = tw(f, [10, 40], [0, 1]);
  const visOut = tw(f, [out, out + 12], [1, 0]);

  // photons émis à chaque saut : onde qui part vers la droite-haut
  const photon = (j: number, i: number) => {
    const t = f - j;
    if (t < 0 || t > 60) return null;
    const a0 = (j * 0.045) % (Math.PI * 2);
    const sx = CX + (LEVELS[2 - i] - 40) * Math.cos(a0);
    const sy = CY + (LEVELS[2 - i] - 40) * Math.sin(a0);
    const dist = t * 14;
    const pts: string[] = [];
    for (let s = 0; s <= 140; s += 4) {
      const d = dist - s;
      if (d < 0) continue;
      pts.push(`${sx + d * Math.cos(a0)},${sy + d * Math.sin(a0) + Math.sin((d / 18) * Math.PI) * 14 * (1 - s / 140)}`);
    }
    return <polyline key={j} points={pts.join(" ")} fill="none" stroke={C.orange} strokeWidth={3} opacity={1 - t / 60} strokeLinecap="round" />;
  };

  // escalier d'énergie (graphique bas droite)
  const gx = 1610, gy = 930, gw = 210, gh = 170;
  const draw = tw(f, [40, 100], [0, 1]);
  return (
    <AbsoluteFill>
      <Backdrop />
      <ChapterText
        num="01"
        kicker="Quanta"
        title={[<>L'énergie s'échange</>, <>par <Em>paquets</Em>.</>]}
        body="Un électron saute d'un niveau d'énergie à l'autre, jamais entre les deux, et émet un photon."
        out={out}
      />
      <svg width={1920} height={1080} style={{ position: "absolute", opacity: visIn * visOut }}>
        <defs>
          <radialGradient id="glow">
            <stop offset="0" stopColor={C.cyan} stopOpacity="0.9" />
            <stop offset="1" stopColor={C.cyan} stopOpacity="0" />
          </radialGradient>
        </defs>
        {LEVELS.map((r, i) => (
          <g key={r}>
            <circle cx={CX} cy={CY} r={r} fill="none" stroke={C.ink} strokeOpacity={0.25} strokeDasharray="2 8" strokeWidth={2}
              strokeDashoffset={-f * 0.5} />
            <text x={CX + r * 0.71 + 12} y={CY - r * 0.71 - 8} fill={C.dim} fontFamily={mono} fontSize={22}>E{i + 1}</text>
          </g>
        ))}
        <circle cx={CX} cy={CY} r={60} fill="url(#glow)" opacity={0.35} />
        <circle cx={CX} cy={CY} r={14} fill={C.ink} />
        {jumps.map((j, i) => photon(j, i))}
        <circle cx={ex} cy={ey} r={34} fill="url(#glow)" />
        <circle cx={ex} cy={ey} r={9} fill={C.cyan} />
        {/* mini graphique : continu (pointillé) vs quantifié (escalier) */}
        <g opacity={tw(f, [40, 60], [0, 1])}>
          <line x1={gx} y1={gy} x2={gx + gw} y2={gy} stroke={C.dim} strokeWidth={1.5} />
          <line x1={gx} y1={gy} x2={gx} y2={gy - gh} stroke={C.dim} strokeWidth={1.5} />
          <line x1={gx} y1={gy} x2={gx + gw * draw} y2={gy - gh * draw} stroke={C.ink} strokeOpacity={0.4} strokeDasharray="6 8" strokeWidth={2} />
          <polyline
            points={[0, 1, 2, 3, 4].flatMap((k) => [`${gx + (k * gw) / 5},${gy - (k * gh) / 5}`, `${gx + ((k + 1) * gw) / 5},${gy - (k * gh) / 5}`]).join(" ")}
            fill="none" stroke={C.cyan} strokeWidth={4} strokeDasharray={1400} strokeDashoffset={1400 * (1 - draw)} strokeLinejoin="round"
          />
          <text x={gx} y={gy + 40} fill={C.dim} fontFamily={mono} fontSize={20}>CONTINU ⋯  QUANTIFIÉ ━</text>
        </g>
      </svg>
    </AbsoluteFill>
  );
};
