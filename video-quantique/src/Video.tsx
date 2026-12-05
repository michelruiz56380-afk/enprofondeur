import React from "react";
import { AbsoluteFill, Sequence, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { Intro } from "./scenes/Intro";
import { Quanta } from "./scenes/Quanta";
import { DoubleSlit } from "./scenes/DoubleSlit";
import { Measure } from "./scenes/Measure";
import { Uncertainty } from "./scenes/Uncertainty";
import { Outro } from "./scenes/Outro";

/** Bornes des scènes (images, 30 i/s), calées au milieu des silences de la voix montée (voir assembler-audio.sh) */
export const CUTS = [0, 119, 395, 687, 887, 1091, 1331];
export const TOTAL = CUTS[CUTS.length - 1];
const SCENES = [Intro, Quanta, DoubleSlit, Measure, Uncertainty, Outro];

export const Video: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#05060A" }}>
    {SCENES.map((Scene, i) => (
      <Sequence key={i} from={CUTS[i]} durationInFrames={CUTS[i + 1] - CUTS[i]} name={Scene.name}>
        <Scene dur={CUTS[i + 1] - CUTS[i]} />
      </Sequence>
    ))}
    <Audio src={staticFile("voix-montee.wav")} />
    <Audio src={staticFile("nappe.wav")} volume={0.5} />
  </AbsoluteFill>
);
