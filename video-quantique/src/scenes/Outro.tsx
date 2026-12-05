import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Backdrop, C, Em, mono, sans, tw } from "../theme";

const S = { fill: "none", stroke: C.cyan, strokeWidth: 3, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
const ICONS: { label: string; sub: string; svg: React.ReactNode }[] = [
  { label: "Laser", sub: "lumière cohérente", svg: <><rect x="10" y="48" width="56" height="34" rx="6" {...S} /><path d="M66 65 H128" {...S} /><path d="M100 50 L128 65 L100 80" {...S} /></> },
  { label: "Puces", sub: "transistors", svg: <><rect x="34" y="34" width="72" height="72" rx="8" {...S} /><rect x="54" y="54" width="32" height="32" {...S} />{[46, 70, 94].map((p) => <path key={p} d={`M${p} 34 V18 M${p} 106 V122 M34 ${p} H18 M106 ${p} H122`} {...S} />)}</> },
  { label: "IRM", sub: "spin des noyaux", svg: <><circle cx="70" cy="70" r="50" {...S} /><circle cx="70" cy="70" r="22" {...S} /><path d="M20 70 H120" {...S} /></> },
  { label: "GPS", sub: "horloges atomiques", svg: <><circle cx="70" cy="70" r="48" {...S} /><path d="M70 36 V70 L94 84" {...S} /><circle cx="70" cy="70" r="4" fill={C.cyan} /></> },
];

export const Outro: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const recap = Math.round(dur * 0.62);
  const cardsOut = tw(f, [recap - 14, recap], [1, 0]);
  return (
    <AbsoluteFill>
      <Backdrop hue={C.cyan} />
      <div style={{ position: "absolute", top: 180, width: "100%", textAlign: "center", fontFamily: sans, fontWeight: 600, fontSize: 104, letterSpacing: "-0.04em", color: C.ink, opacity: tw(f, [4, 24], [0, 1]) * cardsOut, translate: `0px ${tw(f, [4, 30], [30, 0])}px` }}>
        Étrange ? Oui. Mais <Em>partout</Em>.
      </div>
      <div style={{ position: "absolute", top: 450, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 70, opacity: cardsOut }}>
        {ICONS.map((ic, i) => {
          const d = 30 + i * 12;
          return (
            <div key={ic.label} style={{ width: 330, height: 360, border: `1px solid ${C.faint}`, borderRadius: 24, background: "rgba(255,255,255,0.025)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 22, opacity: tw(f, [d, d + 16], [0, 1]), translate: `0px ${tw(f, [d, d + 26], [50, 0])}px` }}>
              <svg width={140} height={140} viewBox="0 0 140 140" style={{ strokeDasharray: 600, strokeDashoffset: tw(f, [d + 4, d + 40], [600, 0]) }}>{ic.svg}</svg>
              <div style={{ fontFamily: sans, fontWeight: 600, fontSize: 48, color: C.ink, letterSpacing: "-0.02em" }}>{ic.label}</div>
              <div style={{ fontFamily: mono, fontSize: 21, color: C.dim, letterSpacing: "0.14em", textTransform: "uppercase" }}>{ic.sub}</div>
            </div>
          );
        })}
      </div>
      {/* récapitulatif + titre final */}
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: tw(f, [recap, recap + 16], [0, 1]) * tw(f, [dur - 18, dur - 2], [1, 0]) }}>
        <div style={{ display: "flex", gap: 46, fontFamily: mono, fontSize: 28, letterSpacing: "0.2em", textTransform: "uppercase", color: C.dim }}>
          {["Quanta", "Dualité", "Probabilités", "Incertitude"].map((w, i) => (
            <span key={w} style={{ opacity: tw(f, [recap + i * 5, recap + i * 5 + 12], [0, 1]) }}>
              <span style={{ color: C.cyan }}>0{i + 1}</span> {w}
            </span>
          ))}
        </div>
        <div style={{ fontFamily: sans, fontWeight: 600, fontSize: 132, letterSpacing: "-0.045em", color: C.ink, marginTop: 40, opacity: tw(f, [recap + 20, recap + 40], [0, 1]), filter: `blur(${tw(f, [recap + 20, recap + 40], [12, 0])}px)` }}>
          La physique <Em>quantique</Em>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
