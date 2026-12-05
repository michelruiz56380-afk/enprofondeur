import React from "react";
import { AbsoluteFill, Easing, interpolate, random, useCurrentFrame } from "remotion";
import { continueRender, delayRender, staticFile } from "remotion";

// Polices embarquées (OFL, via @fontsource) : pas de téléchargement au rendu.
const RANGES: Record<string, string> = {
  latin: "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
  "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF",
  greek: "U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF",
};
const faces: FontFace[] = [];
const add = (family: string, file: string, subsets: string[], weights: string[], style = "normal") => {
  for (const sub of subsets)
    for (const w of weights)
      faces.push(new FontFace(family, `url(${staticFile(`fonts/${file}-${sub}-${w}-${style}.woff2`)})`, { weight: w, style, unicodeRange: RANGES[sub] }));
};
add("Inter", "inter", ["latin", "latin-ext", "greek"], ["400", "500", "600"]);
add("Instrument Serif", "instrument-serif", ["latin", "latin-ext"], ["400"], "italic");
add("JetBrains Mono", "jetbrains-mono", ["latin", "latin-ext", "greek"], ["400", "500"]);
const handle = delayRender("Chargement des polices");
Promise.all(faces.map((f) => f.load().then(() => document.fonts.add(f)))).then(() => continueRender(handle));

export const sans = "Inter, sans-serif";
export const serif = "'Instrument Serif', serif";
export const mono = "'JetBrains Mono', monospace";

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
  <span style={{ fontFamily: serif, fontStyle: "italic", fontWeight: 400, color, fontSize: "1.12em", letterSpacing: 0 }}>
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
