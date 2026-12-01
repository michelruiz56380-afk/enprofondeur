# Génère la scène « −62 m » (SVG à l'échelle : 7 px = 1 m)
S = 7
TOP = 50                     # niveau de la surface
BOT = TOP + 62 * S           # fond, à 62 m
W, H = 640, BOT + 60


def tower():
    """Tour de Pise ≈ 56,7 m, diamètre ≈ 15,5 m, inclinaison ≈ 4°."""
    h = 56.7 * S
    cx, w = 486, 15.5 * S
    x0 = cx - w / 2
    out = [f'<g class="pisa" transform="rotate(4 {cx} {BOT})">']
    base_h = 11 * S
    tier_h = (h - base_h - 9 * S) / 6
    y = BOT
    tiers = [(base_h, w)] + [(tier_h, w)] * 6 + [(9 * S, w * 0.68)]
    for i, (th, tw) in enumerate(tiers):
        tx = cx - tw / 2
        y -= th
        out.append(f'<rect x="{tx:.1f}" y="{y:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="2"/>')
        # arcades
        n = 7 if tw == w else 5
        step = tw / n
        aw = step * 0.56
        top = y + th * 0.30
        for k in range(n):
            ax = tx + step * k + (step - aw) / 2
            r = aw / 2
            out.append(f'<path class="arc" d="M{ax:.1f} {y + th - 3:.1f}V{top + r:.1f}a{r:.1f} {r:.1f} 0 0 1 {aw:.1f} 0V{y + th - 3:.1f}"/>')
        out.append(f'<line class="band" x1="{tx:.1f}" x2="{tx + tw:.1f}" y1="{y + 2:.1f}" y2="{y + 2:.1f}"/>')
    out.append('</g>')
    return '\n'.join(out), BOT - h


def build():
    t, ttop = tower()
    ticks = []
    for m in range(0, 61, 10):
        y = TOP + m * S
        ticks.append(f'<line x1="44" x2="58" y1="{y}" y2="{y}"/><text x="38" y="{y + 4}" text-anchor="end">{m} m</text>')
    return f'''<svg class="dive-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="diveTitle diveDesc">
  <title id="diveTitle">Une apnée à 62 mètres, comparée à la tour de Pise</title>
  <desc id="diveDesc">Un chasseur sous-marin descend en apnée le long d'un câble jusqu'à 62 mètres, attrape un poisson et remonte. À côté, la tour de Pise (57 mètres) posée au fond : son sommet reste 5 mètres sous la surface.</desc>
  <defs>
    <linearGradient id="dvWater" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3fb4e6"/><stop offset=".35" stop-color="#1667a8"/><stop offset=".75" stop-color="#0a2f66"/><stop offset="1" stop-color="#041634"/>
    </linearGradient>
    <linearGradient id="dvRay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <linearGradient id="dvSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe9ff" stop-opacity=".0"/><stop offset="1" stop-color="#bfe9ff" stop-opacity=".18"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="{W}" height="{TOP}" fill="url(#dvSky)"/>
  <rect x="0" y="{TOP}" width="{W}" height="{H - TOP}" fill="url(#dvWater)" rx="0"/>
  <path class="ray" d="M150 {TOP} L110 {BOT} L190 {BOT} L190 {TOP}Z" fill="url(#dvRay)"/>
  <path class="ray r2" d="M330 {TOP} L300 {BOT - 120} L370 {BOT - 120} L360 {TOP}Z" fill="url(#dvRay)"/>
  <path class="surface" d="M0 {TOP} Q40 {TOP - 5} 80 {TOP} T160 {TOP} T240 {TOP} T320 {TOP} T400 {TOP} T480 {TOP} T560 {TOP} T640 {TOP}"/>
  <text class="lbl" x="70" y="{TOP - 14}">Surface</text>
  <path class="seabed" d="M0 {BOT} C120 {BOT - 6} 220 {BOT + 4} 330 {BOT - 2} S560 {BOT + 6} 640 {BOT - 4} V{H} H0Z"/>
  <g class="ruler">{''.join(ticks)}</g>
  <line class="mark62" x1="44" x2="{W}" y1="{BOT}" y2="{BOT}"/>
  <text class="lbl strong" x="64" y="{BOT - 8}">−62 m</text>
  {t}
  <line class="mark5" x1="420" x2="{W - 8}" y1="{ttop:.1f}" y2="{ttop:.1f}"/>
  <text class="lbl small" x="{W - 10}" y="{ttop - 8:.1f}" text-anchor="end">sommet : −5 m</text>
  <text class="lbl small" x="{W - 10}" y="{BOT + 26}" text-anchor="end">Tour de Pise · 57 m</text>
  <line class="rope" x1="236" x2="236" y1="{TOP - 8}" y2="{BOT}"/>
  <ellipse class="buoy" cx="236" cy="{TOP - 6}" rx="16" ry="9"/>
  <g id="dvFish" class="fish" transform="translate(268 {BOT - 16})">
    <path d="M-16 0 C-8 -9 8 -9 14 0 C8 9 -8 9 -16 0Z"/><path d="M14 0 L24 -8 L22 0 L24 8Z"/><circle cx="-9" cy="-2" r="1.6" class="eye"/>
  </g>
  <g id="dvDiver" class="diver" transform="translate(248 {TOP + 10})">
    <path class="fin" d="M-6 -16 L-13 -50 L-2 -50 L-1 -16Z"/><path class="fin" d="M6 -16 L13 -50 L2 -50 L1 -16Z"/>
    <rect x="-7" y="-18" width="14" height="30" rx="6"/>
    <circle cx="0" cy="18" r="7"/>
    <path class="arm" d="M-6 10 L-3 30" /><path class="arm" d="M6 10 L3 30"/>
  </g>
  <g class="depth"><rect x="292" y="{TOP + 14}" width="120" height="50" rx="12"/><text id="dvDepth" x="352" y="{TOP + 48}" text-anchor="middle">0 m</text></g>
</svg>'''


if __name__ == '__main__':
    print(build())
