#!/usr/bin/env bash
# Monte la voix off : 0,5 s d'amorce, 0,45 s de respiration ajoutée entre chaque chapitre, 1,3 s de fin.
# Coupes placées au milieu des silences détectés (ffmpeg silencedetect) dans voix-A.mp3.
set -euo pipefail
cd "$(dirname "$0")/public"
CUTS=(0 3.25 12.0 21.27 27.5 33.83 40.32)
LEAD=0.5; GAP=0.45; TAIL=1.3
args=(); filt=""; n=0
for i in $(seq 0 5); do
  a=${CUTS[$i]}; b=${CUTS[$((i+1))]}
  filt+="[0:a]atrim=$a:$b,asetpts=PTS-STARTPTS[s$i];"
done
filt+="anullsrc=r=44100:cl=mono,atrim=0:$LEAD[lead];"
for i in 1 2 3 4 5; do filt+="anullsrc=r=44100:cl=mono,atrim=0:$GAP[g$i];"; done
filt+="anullsrc=r=44100:cl=mono,atrim=0:$TAIL[tail];"
filt+="[lead][s0][g1][s1][g2][s2][g3][s3][g4][s4][g5][s5][tail]concat=n=13:v=0:a=1[out]"
ffmpeg -y -loglevel error -i voix-A.mp3 -filter_complex "$filt" -map "[out]" -ar 44100 -ac 1 voix-montee.wav
# Nappe grave discrète (synthétisée, sans droits)
D=$(python3 -c "import sys;print(round(sum([3.25,8.75,9.27,6.23,6.33,6.49])+$LEAD+5*$GAP+$TAIL,3))")
ffmpeg -y -loglevel error \
  -f lavfi -i "sine=f=55:d=$D" -f lavfi -i "sine=f=82.41:d=$D" -f lavfi -i "sine=f=110.3:d=$D" -f lavfi -i "anoisesrc=d=$D:c=pink:a=0.5" \
  -filter_complex "[0][1][2]amix=3,tremolo=f=0.18:d=0.5[p];[3]lowpass=f=600,highpass=f=200[n];[p][n]amix=2:weights=1 0.25,lowpass=f=900,volume=0.22,afade=t=in:d=2,afade=t=out:st=$(python3 -c "print($D-2.5)"):d=2.5[out]" \
  -map "[out]" -ar 44100 -ac 1 nappe.wav
echo "durée totale : $D s"
