import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { Backdrop, C, Em, mono, sans, tw, inOut } from "../theme";

// rayons tirés selon une loi ~ r² e^(-2r) (orbitale 1s), angles uniformes
const CLOUD = Array.from({ length: 700 }, (_, i) => {
  let r = 0;
  for (let k = 0; k < 3; k++) r += -Math.log(1 - random(`r${i}-${k}`) * 0.999);
  return [r * 38, random(`a${i}`) * Math.PI * 2] as const;
});

const SCALES = ["1 m", "1 cm", "1 mm", "0,1 mm", "1 µm", "0,1 µm", "10 nm", "1 nm", "0,1 nm"];

export const Intro: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  // zoom : z passe de 0 à 8 (une puissance de 10 par anneau)
  const z = tw(f, [0, dur - 30], [0, SCALES.length - 1], inOut);
  const label = SCALES[Math.round(z)];
  const atom = tw(f, [dur - 50, dur - 15], [0, 1]);
  return (
    <AbsoluteFill>
      <Backdrop hue={C.cyan} />
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        <defs>
          <radialGradient id="nuc">
            <stop offset="0" stopColor={C.cyan} stopOpacity="1" />
            <stop offset="1" stopColor={C.cyan} stopOpacity="0" />
          </radialGradient>
        </defs>
        {SCALES.map((s, k) => {
          const r = 260 * Math.pow(3.2, z - k);
          if (r < 2 || r > 3000) return null;
          const o = Math.min(1, r / 60) * Math.min(1, 1600 / r) * (1 - atom * 0.7);
          return (
            <g key={s} opacity={o}>
              <circle cx={960} cy={540} r={r} fill="none" stroke={C.ink} strokeOpacity={0.35} strokeWidth={1.2} />
              <circle cx={960 + r * 0.707} cy={540 - r * 0.707} r={4} fill={C.cyan} />
            </g>
          );
        })}
        {/* atome : noyau + orbites électroniques floues */}
        <g opacity={atom}>
          <circle cx={960} cy={540} r={90} fill="url(#nuc)" opacity={0.25} />
          {/* nuage électronique : probabilité de présence, pas d'orbite */}
          {CLOUD.map(([r, a], i) => (
            <circle key={i} cx={960 + r * Math.cos(a + f * 0.002 * (i % 7))} cy={540 + r * Math.sin(a + f * 0.002 * (i % 7))} r={1.8} fill={C.cyan} opacity={0.55 * Math.min(1, atom * 3 - (i / CLOUD.length) * 2)} />
          ))}
          <circle cx={960} cy={540} r={10} fill={C.ink} />
        </g>
      </svg>
      {/* titre */}
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: tw(f, [dur - 55, dur - 35], [1, 0]) }}>
        <div style={{ fontFamily: mono, fontSize: 24, letterSpacing: "0.3em", color: C.dim, textTransform: "uppercase", opacity: tw(f, [6, 24], [0, 1]) }}>
          Comprendre en 40 secondes
        </div>
        <div
          style={{
            fontFamily: sans,
            fontWeight: 600,
            fontSize: 150,
            letterSpacing: "-0.045em",
            color: C.ink,
            marginTop: 18,
            opacity: tw(f, [10, 34], [0, 1]),
            translate: `0px ${tw(f, [10, 40], [40, 0])}px`,
            filter: `blur(${tw(f, [10, 34], [14, 0])}px)`,
            textShadow: `0 0 60px ${C.bg}`,
          }}
        >
          La physique <Em>quantique</Em>
        </div>
      </AbsoluteFill>
      {/* compteur d'échelle */}
      <div style={{ position: "absolute", left: 150, bottom: 110, fontFamily: mono, fontSize: 26, color: C.dim, letterSpacing: "0.12em", opacity: tw(f, [10, 30], [0, 1]) }}>
        ÉCHELLE&nbsp;&nbsp;<span style={{ color: C.cyan, fontSize: 40 }}>{label}</span>
      </div>
      <div style={{ position: "absolute", left: 150, bottom: 96, width: 480, height: 2, background: C.faint }}>
        <div style={{ width: `${(z / (SCALES.length - 1)) * 100}%`, height: 2, background: C.cyan }} />
      </div>
    </AbsoluteFill>
  );
};
