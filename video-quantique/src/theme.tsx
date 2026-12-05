import React from "react";
import { AbsoluteFill, Easing, interpolate, random, useCurrentFrame } from "remotion";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadSerif } from "@remotion/google-fonts/InstrumentSerif";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";

export const sans = loadInter("normal", {
  weights: ["400", "500", "600"],
  subsets: ["latin", "latin-ext", "greek"],
}).fontFamily;
export const serif = loadSerif("italic", {
  weights: ["400"],
  subsets: ["latin", "latin-ext"],
}).fontFamily;
export const mono = loadMono("normal", {
  weights: ["400", "500"],
  subsets: ["latin", "latin-ext", "greek"],
}).fontFamily;

export const C = {
  bg: "#05060A",
  ink: "#EEEAE3",
  dim: "rgba(238,234,227,0.56)",
  faint: "rgba(238,234,227,0.14)",
  cyan: "#7DF5FF",
  violet: "#9C8CFF",
  orange: "#FF6A3D",
};

export const outExpo = Easing.bezier(0.16, 1, 0.3, 1);
export const inOut = Easing.bezier(0.65, 0, 0.35, 1);

/** clamp + easing raccourci */
export const tw = (
  f: number,
  input: number[],
  output: number[],
  easing: (t: number) => number = outExpo,
) =>
  interpolate(f, input, output, {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing,
  });

/** Fond commun : dégradé profond, grille fine, grain animé, vignette */
export const Backdrop: React.FC<{ hue?: string }> = ({ hue = C.violet }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: C.bg }}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(60% 70% at 72% 50%, ${hue}22 0%, transparent 70%), radial-gradient(40% 50% at 10% 100%, ${C.cyan}10 0%, transparent 70%)`,
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage: `linear-gradient(${C.faint} 1px, transparent 1px), linear-gradient(90deg, ${C.faint} 1px, transparent 1px)`,
          backgroundSize: "120px 120px",
          backgroundPosition: "60px 0px",
          opacity: 0.22,
          maskImage: "radial-gradient(70% 70% at 50% 50%, black, transparent)",
        }}
      />
      <AbsoluteFill style={{ opacity: 0.09, mixBlendMode: "overlay" }}>
        <svg width="100%" height="100%">
          <filter id="g">
            <feTurbulence
              type="fractalNoise"
              baseFrequency="0.9"
              numOctaves="2"
              seed={Math.floor(f / 2) % 50}
            />
          </filter>
          <rect width="100%" height="100%" filter="url(#g)" />
        </svg>
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: "radial-gradient(90% 90% at 50% 50%, transparent 55%, rgba(0,0,0,0.65) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};

/** Mot mis en valeur : serif italique colorée */
export const Em: React.FC<{ children: React.ReactNode; color?: string }> = ({
  children,
  color = C.cyan,
}) => (
  <span style={{ fontFamily: serif, fontWeight: 400, color, fontSize: "1.12em", letterSpacing: 0 }}>
    {children}
  </span>
);

/** Ligne qui monte derrière un masque */
const Line: React.FC<{ children: React.ReactNode; delay: number; out: number }> = ({
  children,
  delay,
  out,
}) => {
  const f = useCurrentFrame();
  return (
    <div style={{ overflow: "hidden", paddingBottom: "0.08em" }}>
      <div
        style={{
          translate: `0px ${tw(f, [delay, delay + 24], [110, 0]) + tw(f, [out, out + 14], [0, -110], inOut)}%`,
        }}
      >
        {children}
      </div>
    </div>
  );
};

/** Colonne de texte pédagogique (gauche) */
export const ChapterText: React.FC<{
  num: string;
  kicker: string;
  title: React.ReactNode[];
  body: string;
  start?: number;
  out: number;
}> = ({ num, kicker, title, body, start = 8, out }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: 150, top: 0, bottom: 0, width: 720, display: "flex", flexDirection: "column", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: mono,
          fontSize: 24,
          letterSpacing: "0.22em",
          textTransform: "uppercase",
          color: C.dim,
          display: "flex",
          alignItems: "center",
          gap: 18,
          opacity: tw(f, [start, start + 16], [0, 1]) * tw(f, [out, out + 10], [1, 0]),
          marginBottom: 34,
        }}
      >
        <span style={{ color: C.cyan }}>{num}</span>
        <span style={{ width: tw(f, [start, start + 30], [0, 60]), height: 1, background: C.dim }} />
        <span>{kicker}</span>
      </div>
      <div style={{ fontFamily: sans, fontWeight: 600, fontSize: 92, lineHeight: 1.04, letterSpacing: "-0.035em", color: C.ink }}>
        {title.map((t, i) => (
          <Line key={i} delay={start + 6 + i * 6} out={out - 2 + i * 2}>
            {t}
          </Line>
        ))}
      </div>
      <div
        style={{
          fontFamily: sans,
          fontSize: 38,
          lineHeight: 1.38,
          color: C.dim,
          marginTop: 40,
          maxWidth: 660,
          opacity: tw(f, [start + 40, start + 64], [0, 1]) * tw(f, [out, out + 10], [1, 0]),
          translate: `0px ${tw(f, [start + 40, start + 64], [24, 0])}px`,
        }}
      >
        {body}
      </div>
    </div>
  );
};

/** Échantillons déterministes d'une densité sur [-1, 1] (rejet) */
export const sampleDensity = (n: number, pdf: (x: number) => number, seed: string) => {
  const out: number[] = [];
  let i = 0;
  while (out.length < n) {
    const x = random(`${seed}-x-${i}`) * 2 - 1;
    if (random(`${seed}-y-${i}`) < pdf(x)) out.push(x);
    i++;
  }
  return out;
};
