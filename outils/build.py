"""Génère les 4 pages d'En Profondeur.
Usage : python3 build.py <dossier_sortie> [--maquette]
--maquette : coordonnées remplacées par des exemples + étiquette « maquette ».
"""
import sys, os

OUT = sys.argv[1]
MAQUETTE = '--maquette' in sys.argv
os.makedirs(OUT, exist_ok=True)

TEL = ('#', 'Téléphone France (exemple)') if MAQUETTE else ('tel:+33763734512', '+33 7 63 73 45 12')
TEL_PF = ('#', 'Téléphone Tahiti (exemple)') if MAQUETTE else ('tel:+68987087218', '+689 87 08 72 18')
MAIL = ('#', 'E-mail (exemple)') if MAQUETTE else ('mailto:info@enprofondeur.fr', 'info@enprofondeur.fr')
RESA_APPEL = '#' if MAQUETTE else 'mailto:info@enprofondeur.fr?subject=' + 'Premier%20appel%20d%C3%A9couverte' + '&amp;body=' + 'Bonjour%20Gr%C3%A9gory%2C%0A%0AJe%20souhaiterais%20r%C3%A9server%20un%20premier%20appel.%0A%0AMes%20disponibilit%C3%A9s%20%3A%0AMon%20t%C3%A9l%C3%A9phone%20%3A%0A'
BADGE = ('<div style="position:fixed;bottom:16px;right:16px;z-index:20;background:#ffd36b;color:#2a1d00;'
         'font:700 .72rem Manrope,sans-serif;padding:7px 12px;border-radius:999px;letter-spacing:.04em">'
         'MAQUETTE DE TRAVAIL · non officielle</div>') if MAQUETTE else ''

PAGES = [('index.html', 'Accueil'), ('about.html', 'Qui suis-je'),
         ('coaching.html', 'Coachings'), ('temoignages.html', 'Témoignages'),
         ('evenements.html', 'Événements')]


def head(title, desc):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
<div id="glow" aria-hidden="true"></div>
<canvas id="snow" aria-hidden="true"></canvas>
{BADGE}'''


def header(current):
    links = ''.join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == current else ""}>{n}</a>'
        for f, n in PAGES[1:])
    mlinks = ''.join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == current else ""}>{n}</a>'
        for f, n in PAGES)
    return f'''
<header class="site">
  <a class="logo" href="index.html">EN PROFONDEUR…</a>
  <nav class="menu" aria-label="Navigation principale">{links}</nav>
  <div class="hdr-actions">
    <button class="btn icon-btn" id="soundBtn" aria-pressed="false" aria-label="Activer la musique d'ambiance" title="Musique d'ambiance (désactivée par défaut)">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>
    </button>
    <a class="btn teal" href="#contact">Réserver un appel</a>
    <button class="btn icon-btn burger" id="burger" aria-expanded="false" aria-controls="mobileNav" aria-label="Menu">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 8h16M4 16h16"/></svg>
    </button>
  </div>
</header>
<nav class="mobile-nav" id="mobileNav" hidden aria-label="Navigation mobile">{mlinks}<a href="#contact" style="color:var(--teal)">Réserver un appel</a></nav>
<div class="side-title" aria-hidden="true"><span>Gregory Ortiz en profondeur</span><i></i></div>
'''


CONTACT = f'''
  <div class="wave-band" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none"><path data-wave="line 18 60 2200 0"/><path data-wave="line 14 80 2800 1"/><path data-wave="line 22 100 3400 2"/></svg></div>
  <section id="contact">
    <div class="fond">
      <div>
        <p class="eyebrow reveal">Premier pas</p>
        <h2 class="reveal">Explorez vos <em>profondeurs..</em></h2>
        <p class="lead reveal">Un premier appel, sans engagement, pour faire connaissance et voir si l’accompagnement vous correspond.</p>
        <ol class="steps reveal">
          <li>Vous choisissez un créneau</li>
          <li>On échange sur votre situation et vos objectifs</li>
          <li>Je vous propose l’accompagnement adapté</li>
        </ol>
        <div class="contact-row reveal">
          <a class="btn teal" href="{RESA_APPEL}">Réserver un premier appel</a>
          <a class="btn" href="{TEL[0]}" title="France">🇫🇷 {TEL[1]}</a>
          <a class="btn" href="{TEL_PF[0]}" title="Tahiti">🇵🇫 {TEL_PF[1]}</a>
          <a class="btn" href="{MAIL[0]}">{MAIL[1]}</a>
        </div>
      </div>
      <div class="round reveal"><img src="img/appel.webp" alt="Grégory Ortiz au téléphone" loading="lazy"></div>
    </div>
  </section>
'''


def footer():
    links = ''.join(f'<a href="{f}">{n}</a>' for f, n in PAGES)
    return f'''</main>
<footer class="site">
  <span>© Grégory Ortiz · En Profondeur</span>
  <nav aria-label="Pied de page">{links}</nav>
  <div class="legal"><a href="mentions-legales.html">Mentions légales</a><span>Made by mimi</span></div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
'''


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ SEO
import json, re as _re, html as _html
BASE = 'https://enprofondeur.fr'
OG_IMAGE = BASE + '/img/og-enprofondeur.jpg'
NAMES = {'index.html': 'Accueil', 'about.html': 'Qui suis-je', 'coaching.html': 'Coachings',
         'temoignages.html': 'Témoignages', 'evenements.html': 'Événements',
         'mentions-legales.html': 'Mentions légales', '404.html': 'Page introuvable'}

BUSINESS = {
    '@type': 'ProfessionalService', '@id': BASE + '/#business',
    'name': 'En Profondeur', 'url': BASE + '/', 'image': OG_IMAGE, 'logo': BASE + '/img/icon-512.png',
    'description': "Coaching de vie, coaching respiratoire, coaching sportif et apnée avec Grégory Ortiz, apnéiste et coach certifié PNL maître praticien. Accompagnements en visio.",
    'telephone': '+68987087218', 'email': 'info@enprofondeur.fr',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Punaauia', 'addressRegion': 'Tahiti', 'addressCountry': 'PF'},
    'areaServed': ['Polynésie française', 'France', 'Monde (en visio)'],
    'priceRange': '150 € – 200 €',
    'founder': {'@id': BASE + '/about.html#gregory'},
}
PERSON = {
    '@type': 'Person', '@id': BASE + '/about.html#gregory', 'name': 'Grégory Ortiz',
    'jobTitle': 'Coach de vie et apnéiste', 'url': BASE + '/about.html', 'image': BASE + '/img/sourire.webp',
    'description': "Apnéiste, ancien compétiteur de pêche sous-marine (3 championnats du monde), instructeur et coach certifié PNL maître praticien.",
    'knowsAbout': ['Coaching de vie', 'Programmation neuro-linguistique', 'Respiration', 'Apnée', 'Pêche sous-marine'],
    'worksFor': {'@id': BASE + '/#business'},
}
SERVICES = [
    ('Coaching de vie', 150, 'Séance d’1 h en visio'),
    ('Coaching respiration et relaxation', 200, 'Plus d’1 h de coaching en visio et un enregistrement personnalisé'),
    ('Coaching sportif', 150, 'Séance en visio'),
    ('Coaching pêche sous-marine', 150, 'Séance en visio'),
    ('Coaching apnée', 150, 'Séance en visio'),
    ('Coaching gagner en profondeur', 150, 'Séance d’1 h en visio'),
    ('Coaching sécurité', 150, 'Séance d’1 h en visio'),
]
EVENT_DATES = ['2026-12-05', '2026-12-06', '2026-12-19', '2026-12-20', '2027-01-09', '2027-01-10',
               '2027-01-23', '2027-01-24', '2027-02-06', '2027-02-07', '2027-02-20', '2027-02-21']


def jsonld(name):
    url = BASE + ('/' if name == 'index.html' else '/' + name)
    g = []
    if name == 'index.html':
        g += [{'@type': 'WebSite', '@id': BASE + '/#website', 'url': BASE + '/', 'name': 'En Profondeur',
               'inLanguage': 'fr-FR', 'publisher': {'@id': BASE + '/#business'}}, BUSINESS, PERSON]
    if name == 'about.html':
        g += [dict(PERSON, mainEntityOfPage=url)]
    if name == 'coaching.html':
        g += [{'@type': 'Service', 'name': n, 'description': d, 'serviceType': 'Coaching',
               'provider': {'@id': BASE + '/#business'}, 'areaServed': 'Monde (en visio)',
               'offers': {'@type': 'Offer', 'price': str(p), 'priceCurrency': 'EUR', 'url': url}} for n, p, d in SERVICES]
    if name == 'evenements.html':
        g += [{'@type': 'Event', 'name': 'Tahiti Freediving Experience',
               'description': "Une journée d'immersion pour explorer l'apnée, le calme intérieur et vos sensations : respiration, technique, mental et 2 séances d'apnée sur câble en mer.",
               'startDate': d, 'endDate': d, 'eventStatus': 'https://schema.org/EventScheduled',
               'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
               'location': {'@type': 'Place', 'name': 'À bord du navire Discovery, Tahiti',
                            'address': {'@type': 'PostalAddress', 'addressRegion': 'Tahiti', 'addressCountry': 'PF'}},
               'image': BASE + '/img/evenements/tahiti-freediving-experience.webp',
               'performer': {'@id': BASE + '/about.html#gregory'},
               'organizer': {'@type': 'Organization', 'name': 'Tahiti Diving Center', 'url': 'https://www.eleutheratahiti.com'},
               'maximumAttendeeCapacity': 6,
               'offers': {'@type': 'Offer', 'price': '49000', 'priceCurrency': 'XPF', 'availability': 'https://schema.org/InStock',
                          'url': 'https://www.eleutheratahiti.com/fr/contact', 'validFrom': '2026-11-01'}} for d in EVENT_DATES]
    if name not in ('index.html', '404.html'):
        g += [{'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': NAMES[name], 'item': url}]}]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))


def seo_head(name, html):
    title = _html.unescape(_re.search(r'<title>(.*?)</title>', html).group(1))
    desc = _html.unescape(_re.search(r'<meta name="description" content="(.*?)">', html).group(1))
    url = BASE + ('/' if name == 'index.html' else '/' + name)
    esc = lambda v: _html.escape(v, quote=True)
    tags = [
        '<meta name="theme-color" content="#0a3a6e">',
        '<link rel="icon" href="img/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="img/icon-32.png" sizes="32x32" type="image/png">',
        '<link rel="apple-touch-icon" href="img/icon-180.png">',
    ]
    if name == '404.html':
        tags.append('<meta name="robots" content="noindex">')
    else:
        tags += [
            f'<link rel="canonical" href="{url}">',
            '<meta property="og:type" content="website">',
            '<meta property="og:site_name" content="En Profondeur">',
            '<meta property="og:locale" content="fr_FR">',
            f'<meta property="og:title" content="{esc(title)}">',
            f'<meta property="og:description" content="{esc(desc)}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{OG_IMAGE}">',
            '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="En Profondeur — Grégory Ortiz, coach de vie et apnéiste">',
            '<meta name="twitter:card" content="summary_large_image">',
        ]
        if not MAQUETTE:
            tags.append(f'<script type="application/ld+json">{jsonld(name)}</script>')
    return html.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',
                        '\n'.join(tags) + '\n<link rel="preconnect" href="https://fonts.googleapis.com">', 1)


def version_assets(html):
    """Ajoute ?v=<empreinte du fichier> aux fichiers locaux (css, js, images, vidéo) :
    dès qu'un fichier change, son adresse change et le navigateur le recharge."""
    import hashlib, re
    def repl(m):
        attr, path = m.group(1), m.group(2)
        f = os.path.join(ROOT, path.lstrip('/'))
        if not os.path.isfile(f):
            return m.group(0)
        h = hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]
        return f'{attr}="{path}?v={h}"'
    return re.sub(r'(src|href|poster)="(/?(?:assets|img)/[^"?#]+)"', repl, html)


def img_sizes(html):
    """Ajoute width/height aux <img> qui n'en ont pas : le navigateur réserve la place (pas de saut de mise en page)."""
    import re
    from PIL import Image
    def repl(m):
        tag = m.group(0)
        if ' width=' in tag:
            return tag
        src = re.search(r'src="/?([^"?#]+)"', tag)
        f = os.path.join(ROOT, src.group(1)) if src else ''
        if not os.path.isfile(f):
            return tag
        w, h = Image.open(f).size
        return tag[:-1].rstrip('/').rstrip() + f' width="{w}" height="{h}">'
    return re.sub(r'<img [^>]*>', repl, html)


def write(name, html):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(version_assets(img_sizes(seo_head(name, html))))


# ------------------------------------------------------------------ ACCUEIL
TESTIMONIAL_SHORT = '''
      <blockquote class="reveal"><p>« Greg m’a d’abord aidé à démêler le nœud de difficultés qui me paralysait. Après chaque échange, je me sentais soulagé et en confiance. »</p><cite>Léo P.</cite></blockquote>
      <blockquote class="reveal"><p>« J’ai pris conscience que je ne respirais pas. Par les exercices qu’il m’a conseillés, j’ai repris vie. Ces 3 mois ont changé ma façon de vivre. »</p><cite>Laure</cite></blockquote>
      <blockquote class="reveal"><p>« Son accompagnement m’a permis d’avoir des clefs que j’utilise encore 3 ans après. J’en suis ressortie grandie ! »</p><cite>Chloé</cite></blockquote>'''

index = head('En Profondeur — Coaching de vie, respiration et apnée',
             'Grégory Ortiz, coach de vie et apnéiste à Tahiti : coaching de vie, respiration, sport et apnée, tous en visio. Premier appel sans engagement.') \
    + header('index.html') + f'''
<main>
  <section id="accueil" class="hero2">
    <div class="hero2-grid">
      <div class="hero2-text">
        <p class="eyebrow reveal">Grégory Ortiz · Coach de vie · PNL · Respiration</p>
        <h1 class="hero2-title"><span class="ln"><span>En</span></span> <span class="ln"><span>Profondeur</span></span><span class="sr-only"> — coaching de vie, respiration et apnée avec Grégory Ortiz</span></h1>
        <strong class="reveal">Clarifier ce qui vous bloque. Reprendre confiance. Retrouver le calme.</strong>
        <p class="reveal">Faites le premier pas vers votre transformation. Plongez avec moi dans cette aventure où, ensemble, nous explorerons vos profondeurs pour révéler votre potentiel.</p>
        <div class="ctas reveal">
          <a class="btn teal" href="#contact">Réserver un premier appel</a>
          <a class="btn" href="#teaser"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>Voir le teaser · 54 s</a>
        </div>
      </div>
      <div class="hero2-visual" aria-hidden="false">
        <div class="morph-halo"></div>
        <div class="morph"></div>
        <img class="bust" id="portrait" src="img/portrait.webp" alt="Portrait de Grégory Ortiz" width="420" height="595">
        <span class="orbit o1"></span><span class="orbit o2"></span>
      </div>
    </div>
    <a class="scroll-cue" href="#teaser" aria-label="Faire défiler"><span></span></a>
    <svg class="hero-waves" viewBox="0 0 1440 600" preserveAspectRatio="none" aria-hidden="true">
      <path data-wave="fill-top 60 170 2600 0"/><path data-wave="fill-top 44 120 3300 1"/><path data-wave="fill-top 30 70 4100 2"/>
    </svg>
    <svg class="wave-sep" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true"><path data-wave="fill-bottom 14 48 1600 0"/><path data-wave="fill-bottom 10 66 2100 1"/></svg>
  </section>

  <section id="teaser">
    <p class="eyebrow reveal">En 54 secondes</p>
    <h2 class="reveal">Plongez <em>avec moi</em></h2>
    <figure class="teaser reveal">
      <video id="teaserVideo" preload="metadata" playsinline poster="img/teaser-poster.webp" src="assets/video/teaser.mp4"></video>
      <button class="teaser-play" id="teaserPlay" aria-label="Lancer le teaser avec le son">
        <span class="disc"><svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg></span>
        <span class="lbl">Regarder le teaser<small>54 s · avec le son</small></span>
      </button>
    </figure>
  </section>

  <section id="pour-qui">
    <p class="eyebrow reveal">Pour qui</p>
    <h2 class="reveal">Vous êtes au bon endroit <em>si…</em></h2>
    <div class="needs">
      <article class="need reveal"><span class="n">01</span><h3>Vous traversez une mauvaise passe</h3><p>Le professionnel, le personnel et le relationnel s’emmêlent, et vous ne savez plus par où commencer.</p></article>
      <article class="need reveal"><span class="n">02</span><h3>Le stress s’est installé dans votre corps</h3><p>Tensions, souffle court, nuits agitées : vous voulez reprendre le contrôle de vos émotions.</p></article>
      <article class="need reveal"><span class="n">03</span><h3>Vous voulez changer de cap</h3><p>Reconversion, nouveau projet, décision importante : vous avez besoin d’y voir clair et d’oser.</p></article>
      <article class="need reveal"><span class="n">04</span><h3>Vous visez un objectif</h3><p>Sportif, professionnel ou dans n’importe quel domaine : vous voulez l’atteindre en gardant la tête froide.</p></article>
      <article class="need reveal"><span class="n">05</span><h3>Vous allez très bien… et voulez aller mieux</h3><p>Tout va bien, mais vous sentez que vous pouvez aller plus loin : toucher l’excellence.</p></article>
    </div>
  </section>

  <section id="approche" class="story">
    <div class="story-head">
      <p class="eyebrow reveal">Je vous accompagne</p>
      <h2 class="reveal">Aller au fond des choses, <em>ne rien laisser au hasard</em></h2>
    </div>
    <div class="story-grid">
      <div class="story-sticky">
        <div class="story-visual" id="storyVisual" data-step="0">
          <div class="sv-blob"></div><div class="sv-blob b2"></div>
          <span class="sv-word" id="storyWord">Intensité</span>
          <span class="sv-dots"><i></i><i></i><i></i></span>
        </div>
      </div>
      <div class="story-steps">
        <article class="ss-step" data-i="0"><span class="ss-num">01</span><h3>Intensité</h3><p>Un engagement total, à 100 % présent pour vous, séance après séance.</p></article>
        <article class="ss-step" data-i="1"><span class="ss-num">02</span><h3>Précision</h3><p>Des outils ajustés en continu selon vos résultats, et des exercices concrets entre les séances.</p></article>
        <article class="ss-step" data-i="2"><span class="ss-num">03</span><h3>Connexion</h3><p>Une écoute sans jugement, qui met à l’aise et permet d’aller là où ça bloque.</p></article>
      </div>
    </div>
  </section>

  <section id="qui-suis-je">
    <div class="recit">
      <div>
        <p class="eyebrow reveal">Je vous parle de moi</p>
        <h2 class="reveal">Ce que la mer <em>m’a appris sur l’humain</em></h2>
        <p class="lead reveal">Je suis Grégory, passionné par le monde sous-marin et par l’accompagnement humain à travers le coaching et la PNL. Ancien champion de pêche sous-marine et apnéiste confirmé, j’ai toujours cherché à allier mes deux amours : l’océan et l’interaction humaine.</p>
        <p class="lead reveal" style="margin-top:14px">Pour moi, réussir signifie aller au fond des choses. Que ce soit sous l’eau, où chaque respiration compte, ou lors d’une séance de coaching, où chaque mot a son importance, je cherche à créer une connexion profonde.</p>
        <a class="more reveal" href="about.html">Lire mon histoire →</a>
      </div>
      <div class="collage reveal">
        <figure class="c1" data-speed=".06"><img src="img/mer.webp" alt="Grégory en mer, en combinaison" loading="lazy"></figure>
        <figure class="c2" data-speed="-.05"><img src="img/noir-blanc.webp" alt="Portrait noir et blanc de Grégory" loading="lazy"></figure>
        <figure class="c3" data-speed=".12"><img src="img/respiration-diaphragme.webp" alt="Grégory assis face à la mer, diaphragme rentré, en exercice de respiration" loading="lazy"></figure>
      </div>
    </div>
    <div class="facts">
      <div class="fact reveal"><b>40 ans</b><span>De passion pour l’apnée et la mer</span></div>
      <div class="fact reveal"><b>3</b><span>Championnats du monde de pêche sous-marine</span></div>
      <div class="fact reveal"><b>18 ans</b><span>Plus jeune moniteur de pêche sous-marine de France</span></div>
      <div class="fact reveal"><b>BPJEPS</b><span>Plongée sans scaphandre</span></div>
      <div class="fact reveal"><b>PNL</b><span>Maître praticien en programmation neuro-linguistique</span></div>
      <div class="fact reveal"><b>Engagé</b><span>Initiation d’enfants malades à l’apnée, sensibilisation à l’écologie marine</span></div>
    </div>
  </section>

  <section id="essayer">
    <p class="eyebrow reveal" style="justify-content:center">Essayez maintenant</p>
    <h2 class="reveal">Une minute pour <em>relâcher la pression</em></h2>
    <p class="lead reveal">Trois cycles de respiration guidée. C’est un aperçu de ce que l’on travaille en coaching respiration.</p>
    <div class="breath reveal" aria-live="polite">
      <div class="ring"></div>
      <div class="orb" id="orb"></div>
      <div><span class="label" id="bLabel">Prêt ?</span><span class="count" id="bCount">3 cycles · 42 s</span></div>
    </div>
    <button class="btn teal" id="bStart">Commencer</button>
    <p class="breath-after" id="bAfter"></p>
  </section>

  <section id="accompagnements">
    <p class="eyebrow reveal">Les programmes</p>
    <h2 class="reveal">Un accompagnement <em>sur mesure</em></h2>
    <p class="visio reveal"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/></svg>Tous mes coachings se font en visio</p>
    <div class="main-offers">
      <article class="offer reveal">
        <h3>Coaching de vie</h3>
        <p>Pour avancer sur un projet, une décision ou une période difficile.</p>
        <ul class="grow">
          <li>Clarifier vos objectifs</li>
          <li>Prendre conscience de vos ressources</li>
          <li>Renforcer votre confiance et votre efficacité</li>
        </ul>
        <div class="price"><div><b>150 €</b> <span>/ séance d’1 h</span><span class="cfp">18 000 CFP</span></div><a class="btn teal small" href="#contact">Réserver</a></div>
      </article>
      <article class="offer reveal">
        <h3>Respiration &amp; relaxation</h3>
        <p>Un coaching ancré dans le réel, issu de l’expérience de l’apnée, pas d’une théorie abstraite.</p>
        <ul class="grow">
          <li>Reprendre le contrôle émotionnel</li>
          <li>Reprendre prise sur sa vie !</li>
          <li>Plus d’1 h de coaching + un enregistrement personnalisé, en écoute illimitée</li>
        </ul>
        <div class="price"><div><b>200 €</b> <span>/ séance de plus d’1 h</span><span class="cfp">24 000 CFP</span></div><a class="btn teal small" href="#contact">Réserver</a></div>
      </article>
    </div>
    <div class="other reveal">
      <h3>Sport &amp; mer</h3>
      <p>Pour les sportifs, apnéistes et chasseurs sous-marins.</p>
      <div class="rows">
        <a class="row" href="coaching.html#coaching-sportif"><b>Coaching sportif</b><span>Boxe, Ironman et autres disciplines</span><em>150 €<small>18 000 CFP</small></em></a>
        <a class="row" href="coaching.html#coaching-peche"><b>Pêche sous-marine</b><span>Tous niveaux, technique et sécurité</span><em>150 €<small>18 000 CFP</small></em></a>
        <a class="row" href="coaching.html#coaching-apnee"><b>Apnée</b><span>Capacité pulmonaire, endurance, sécurité</span><em>150 €<small>18 000 CFP</small></em></a>
        <a class="row" href="coaching.html#coaching-profondeur"><b>Gagner en profondeur</b><span>Séance d’1 h</span><em>150 €<small>18 000 CFP</small></em></a>
        <a class="row" href="coaching.html#coaching-securite"><b>Sécurité</b><span>Bonnes pratiques sous l’eau · 1 h</span><em>150 €<small>18 000 CFP</small></em></a>
      </div>
    </div>
    <a class="more reveal" href="coaching.html">Voir le détail des coachings →</a>
  </section>

  <section id="temoignages">
    <p class="eyebrow reveal">Ils vous parlent de leur expérience</p>
    <h2 class="reveal">Témoignages</h2>
    <div class="voices">{TESTIMONIAL_SHORT}
    </div>
    <a class="more reveal" href="temoignages.html">Lire les 8 témoignages et voir les vidéos →</a>
  </section>
''' + CONTACT + footer()
write('index.html', index)

# ------------------------------------------------------------------ QUI SUIS-JE
about = head('Grégory Ortiz, apnéiste et coach — Qui suis-je ?',
             '40 ans d’apnée, 3 championnats du monde de pêche sous-marine, 62 m de profondeur : le parcours de Grégory Ortiz, coach certifié PNL maître praticien.') \
    + header('about.html') + '''
<main>
  <section class="page-head">
    <svg class="hero-waves page-waves" viewBox="0 0 1440 600" preserveAspectRatio="none" aria-hidden="true">
      <path data-wave="fill-top 60 170 2600 0"/><path data-wave="fill-top 44 120 3300 1"/><path data-wave="fill-top 30 70 4100 2"/>
    </svg>
    <div class="about-head">
      <div>
        <p class="eyebrow reveal">Qui suis-je ?</p>
        <h1 class="emerge">Grégory <em>Ortiz</em></h1>
        <p class="intro reveal">Je suis Grégory Ortiz, enfant des montagnes grenobloises, dont le cœur a été capturé par l’appel du grand large. Ma passion pour l’apnée et la pêche sous-marine a été inspirée par les exploits de Jacques Mayol et immortalisée par le cinéma. Je suis devenu compétiteur, formateur, et même pêcheur professionnel, toujours en quête d’harmonie avec la mer.</p>
        <p class="lead reveal" style="margin-top:16px">À travers l’enseignement, j’ai partagé mon savoir et ma passion pour l’apnée, en prenant soin de véhiculer les valeurs d’écologie et de respect de la nature. Mon parcours est un témoignage vivant de la manière dont une passion peut guider une vie et inspirer les autres.</p>
        <ul class="creds reveal">
          <li>Bac maths / philo</li>
          <li>Niveau DEUG STAPS</li>
          <li>Certifié PNL maître praticien avec Paul Pyronnet</li>
          <li>Certifié par Lionel Calderini</li>
        </ul>
      </div>
      <div class="portrait-card reveal"><img src="img/sourire.webp" alt="Grégory Ortiz, souriant" width="370" height="370"></div>
    </div>
  </section>

  <section class="reperes">
    <p class="eyebrow reveal">Parcours d’athlète</p>
    <h2 class="reveal">Quelques <em>repères</em></h2>
    <div class="rp-grid">
      <div class="rp reveal"><b>40 ans</b><span>de passion pour l’apnée et la mer</span></div>
      <div class="rp reveal"><b>3</b><span>championnats du monde de pêche sous-marine</span></div>
      <div class="rp reveal"><b>18 ans</b><span>plus jeune moniteur de pêche sous-marine de France</span></div>
      <div class="rp reveal"><b>7 min 12 s</b><span>d’apnée statique</span></div>
      <div class="rp reveal"><b>19 × 4 min</b><span>apnées consécutives, avec 45 s de récupération</span></div>
      <div class="rp reveal"><b>−62 m</b><span>un des pêcheurs sous-marins les plus profonds au monde : capture d’un poisson à 62 m, la hauteur d’un immeuble de 24 étages</span></div>
    </div>
    <div class="rp-list">
      <div class="rp-item reveal"><b>Haut niveau</b><span>Athlète inscrit sur la liste ministérielle des sportifs de haut niveau</span></div>
      <div class="rp-item reveal"><b>Bataillon de Joinville</b><span>Service militaire au sein du bataillon des sportifs d’élite</span></div>
      <div class="rp-item reveal"><b>Funambule de l’océan</b><span>Pêche dans les coursives obscures des épaves du Débarquement, en Normandie</span></div>
      <div class="rp-item reveal"><b>Spéléo sous-marine</b><span>Pêche sous-marine ultra-engagée dans des grottes, véritables labyrinthes</span></div>
    </div>
  </section>

  <section class="dive" id="moins-62">
    <div class="dive-grid">
      <figure class="dive-scene reveal">
<svg class="dive-svg" viewBox="0 0 640 544" role="img" aria-labelledby="diveTitle diveDesc">
  <title id="diveTitle">Une apnée à 62 mètres, comparée à la tour de Pise</title>
  <desc id="diveDesc">Un chasseur sous-marin descend en apnée le long d'un câble jusqu'à 62 mètres, attrape un poisson et remonte. À côté, la tour de Pise (57 mètres) posée au fond : son sommet reste 5 mètres sous la surface.</desc>
  <defs>
    <linearGradient id="dvWater" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3fb4e6"/><stop offset=".35" stop-color="#1667a8"/><stop offset=".75" stop-color="#0a2f66"/><stop offset="1" stop-color="#041634"/>
    </linearGradient>
    <linearGradient id="dvRay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <linearGradient id="dvSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe9ff" stop-opacity=".0"/><stop offset="1" stop-color="#bfe9ff" stop-opacity=".18"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="640" height="50" fill="url(#dvSky)"/>
  <rect x="0" y="50" width="640" height="494" fill="url(#dvWater)" rx="0"/>
  <path class="ray" d="M150 50 L110 484 L190 484 L190 50Z" fill="url(#dvRay)"/>
  <path class="ray r2" d="M330 50 L300 364 L370 364 L360 50Z" fill="url(#dvRay)"/>
  <path class="surface" d="M0 50 Q40 45 80 50 T160 50 T240 50 T320 50 T400 50 T480 50 T560 50 T640 50"/>
  <text class="lbl" x="70" y="36">Surface</text>
  <path class="seabed" d="M0 484 C120 478 220 488 330 482 S560 490 640 480 V544 H0Z"/>
  <g class="ruler"><line x1="44" x2="58" y1="50" y2="50"/><text x="38" y="54" text-anchor="end">0 m</text><line x1="44" x2="58" y1="120" y2="120"/><text x="38" y="124" text-anchor="end">10 m</text><line x1="44" x2="58" y1="190" y2="190"/><text x="38" y="194" text-anchor="end">20 m</text><line x1="44" x2="58" y1="260" y2="260"/><text x="38" y="264" text-anchor="end">30 m</text><line x1="44" x2="58" y1="330" y2="330"/><text x="38" y="334" text-anchor="end">40 m</text><line x1="44" x2="58" y1="400" y2="400"/><text x="38" y="404" text-anchor="end">50 m</text><line x1="44" x2="58" y1="470" y2="470"/><text x="38" y="474" text-anchor="end">60 m</text></g>
  <line class="mark62" x1="44" x2="640" y1="484" y2="484"/>
  <text class="lbl strong" x="64" y="476">−62 m</text>
  <g class="pisa" transform="rotate(4 486 484)">
<rect x="431.8" y="407.0" width="108.5" height="77.0" rx="2"/>
<path class="arc" d="M435.2 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M450.7 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M466.2 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M481.7 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M497.2 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M512.7 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<path class="arc" d="M528.2 481.0V434.4a4.3 4.3 0 0 1 8.7 0V481.0"/>
<line class="band" x1="431.8" x2="540.2" y1="409.0" y2="409.0"/>
<rect x="431.8" y="364.2" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M450.7 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M466.2 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M481.7 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M497.2 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M512.7 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<path class="arc" d="M528.2 404.0V381.4a4.3 4.3 0 0 1 8.7 0V404.0"/>
<line class="band" x1="431.8" x2="540.2" y1="366.2" y2="366.2"/>
<rect x="431.8" y="321.4" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M450.7 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M466.2 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M481.7 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M497.2 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M512.7 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<path class="arc" d="M528.2 361.2V338.6a4.3 4.3 0 0 1 8.7 0V361.2"/>
<line class="band" x1="431.8" x2="540.2" y1="323.4" y2="323.4"/>
<rect x="431.8" y="278.6" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M450.7 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M466.2 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M481.7 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M497.2 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M512.7 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<path class="arc" d="M528.2 318.4V295.7a4.3 4.3 0 0 1 8.7 0V318.4"/>
<line class="band" x1="431.8" x2="540.2" y1="280.6" y2="280.6"/>
<rect x="431.8" y="235.7" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M450.7 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M466.2 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M481.7 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M497.2 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M512.7 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<path class="arc" d="M528.2 275.6V252.9a4.3 4.3 0 0 1 8.7 0V275.6"/>
<line class="band" x1="431.8" x2="540.2" y1="237.7" y2="237.7"/>
<rect x="431.8" y="192.9" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M450.7 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M466.2 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M481.7 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M497.2 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M512.7 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<path class="arc" d="M528.2 232.7V210.1a4.3 4.3 0 0 1 8.7 0V232.7"/>
<line class="band" x1="431.8" x2="540.2" y1="194.9" y2="194.9"/>
<rect x="431.8" y="150.1" width="108.5" height="42.8" rx="2"/>
<path class="arc" d="M435.2 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M450.7 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M466.2 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M481.7 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M497.2 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M512.7 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<path class="arc" d="M528.2 189.9V167.3a4.3 4.3 0 0 1 8.7 0V189.9"/>
<line class="band" x1="431.8" x2="540.2" y1="152.1" y2="152.1"/>
<rect x="449.1" y="87.1" width="73.8" height="63.0" rx="2"/>
<path class="arc" d="M452.4 147.1V110.1a4.1 4.1 0 0 1 8.3 0V147.1"/>
<path class="arc" d="M467.1 147.1V110.1a4.1 4.1 0 0 1 8.3 0V147.1"/>
<path class="arc" d="M481.9 147.1V110.1a4.1 4.1 0 0 1 8.3 0V147.1"/>
<path class="arc" d="M496.6 147.1V110.1a4.1 4.1 0 0 1 8.3 0V147.1"/>
<path class="arc" d="M511.4 147.1V110.1a4.1 4.1 0 0 1 8.3 0V147.1"/>
<line class="band" x1="449.1" x2="522.9" y1="89.1" y2="89.1"/>
</g>
  <line class="mark5" x1="420" x2="632" y1="87.1" y2="87.1"/>
  <text class="lbl small" x="630" y="79.1" text-anchor="end">sommet : −5 m</text>
  <text class="lbl small" x="630" y="510" text-anchor="end">Tour de Pise · 57 m</text>
  <line class="rope" x1="236" x2="236" y1="42" y2="484"/>
  <ellipse class="buoy" cx="236" cy="44" rx="16" ry="9"/>
  <g id="dvFish" class="fish" transform="translate(268 468)">
    <path d="M-16 0 C-8 -9 8 -9 14 0 C8 9 -8 9 -16 0Z"/><path d="M14 0 L24 -8 L22 0 L24 8Z"/><circle cx="-9" cy="-2" r="1.6" class="eye"/>
  </g>
  <g id="dvDiver" class="diver" transform="translate(248 60)">
    <path class="fin" d="M-6 -16 L-13 -50 L-2 -50 L-1 -16Z"/><path class="fin" d="M6 -16 L13 -50 L2 -50 L1 -16Z"/>
    <rect x="-7" y="-18" width="14" height="30" rx="6"/>
    <circle cx="0" cy="18" r="7"/>
    <path class="arm" d="M-6 10 L-3 30" /><path class="arm" d="M6 10 L3 30"/>
  </g>
  <g class="depth"><rect x="292" y="64" width="120" height="50" rx="12"/><text id="dvDepth" x="352" y="98" text-anchor="middle">0 m</text></g>
</svg>
      </figure>
      <div class="dive-text">
        <p class="eyebrow reveal">Ce que représentent 62 mètres</p>
        <h2 class="reveal">Plus profond que la tour de Pise <em>est haute</em></h2>
        <p class="lead reveal">Une seule inspiration. Descendre jusqu’à 62 m, chasser, puis remonter à la surface.</p>
        <p class="lead reveal" style="margin-top:14px">Posée au fond, la tour de Pise (57 m) garderait encore son sommet <strong>5 m sous l’eau</strong>. C’est un immeuble d’environ 24 étages, parcouru deux fois, sans respirer.</p>
      </div>
    </div>
  </section>

  <div class="wave-band" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none"><path data-wave="line 18 60 2200 0"/><path data-wave="line 14 80 2800 1"/><path data-wave="line 22 100 3400 2"/></svg></div>
  <section class="story" style="padding-top:2vh">
    <article class="chapter reveal">
      <div class="mark">Grenoble<small>Les origines</small></div>
      <div>
        <p>Je suis né à Grenoble, une ville nichée au cœur des montagnes, mais c’est vers les vastes étendues bleues des océans que mon cœur d’enfant a toujours penché. Je rêve d’océans, de profondeurs abyssales et de la liberté offerte par l’apnée. Avant même que Luc Besson immortalise l’apnée dans son film « Le Grand Bleu », je m’étais déjà plongé dans la lecture de « Homo Delphinus » de Jacques Mayol, un pionnier qui a su briser les frontières entre l’homme et la mer. L’apnée et la pêche étaient alors des mondes inexplorés, surtout pour un jeune des Alpes.</p>
        <p>L’incrédulité était mon quotidien lorsque je racontais à mon entourage que Jacques Mayol pouvait cesser de respirer pendant cinq minutes sans effort. Moi-même, idolâtrant ce héros, je doutais pourtant de pouvoir atteindre de telles prouesses. Cependant, avec un record personnel avoisinant les trois minutes, je me sentais presque sorti d’un autre monde.</p>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">16 – 36 ans<small>La compétition</small></div>
      <div>
        <p>À 16 ans, je commençais déjà à me distinguer dans les compétitions de pêche sous-marine et à 18 ans, je devenais le plus jeune moniteur de cette discipline en France. Ma vie était rythmée par l’eau, par la profondeur et par un engagement sans faille envers la discipline qui définissait mon existence.</p>
        <div class="photo"><img src="img/mer.webp" alt="Grégory en mer, en combinaison d'apnée" loading="lazy"></div>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">Transmettre<small>L’enseignement</small></div>
      <div>
        <p>Enseigner l’apnée au sein de ma fédération est devenu une seconde nature pour moi. J’ai investi dans cette passion en participant activement à des groupes de réflexion, surtout après le succès populaire du « Grand Bleu ».</p>
        <ul class="diplomas"><li>BPJEPS</li><li>Instructeur CMAS</li><li>Instructeur AIDA</li><li>Instructeur PADI</li></ul>
        <div class="photo"><img src="img/enfant-apnee.webp" alt="Grégory dans l'eau avec un jeune élève équipé de brassards" loading="lazy"></div>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">2350 m<small>Deux mondes</small></div>
      <div>
        <p>Ma passion pour l’apnée ne se limitait pas aux bassins de compétition. Je l’ai emportée avec moi sur les pistes enneigées, en donnant des cours dans une piscine à 2350 mètres d’altitude. Là, j’ai appris à des montagnards à retenir leur souffle.</p>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">La mer<small>Pêcheur</small></div>
      <div>
        <p>Par la suite, je suis devenu pêcheur professionnel, <strong>exclusivement en apnée</strong>, et capitaine 200, en communion avec la mer. Cette pratique me permettait de sélectionner avec soin et respect les espèces que je remontais à la surface, dans un geste que je considère comme une pêche sélective, respectueuse de la biodiversité marine.</p>
        <div class="photo tall"><img src="img/noir-blanc.webp" alt="Portrait noir et blanc de Grégory" loading="lazy"></div>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">S’engager<small>Les causes</small></div>
      <div>
        <p>J’ai également consacré du temps à des causes nobles, comme initier à l’apnée des enfants atteints de cancer, ou sensibiliser les jeunes générations à l’écologie marine. Chaque souffle retenu, chaque plongée, était une leçon de vie, un rappel de la fragilité de notre existence et de celle de notre planète.</p>
      </div>
    </article>

    <article class="chapter reveal">
      <div class="mark">Aujourd’hui<small>Transmettre encore</small></div>
      <div>
        <p>Aujourd’hui, je continue de partager mon expérience, de transmettre ce respect profond pour l’apnée et l’océan. La mer est au cœur de ma vie, et chaque immersion est un retour aux sources, un voyage intérieur aussi profond que les eaux dans lesquelles je plonge. Le BPJEPS plongée sans scaphandre n’est pas seulement un diplôme pour moi, c’est la reconnaissance d’un parcours de vie dédié à la passion de l’apnée.</p>
        <a class="more" href="coaching.html">Découvrir mes coachings →</a>
        <p class="visio reveal"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/></svg>Tous mes coachings se font en visio</p>
      </div>
    </article>
  </section>

  <section id="medias">
    <p class="eyebrow reveal">Dans les médias</p>
    <h2 class="reveal">Ils m’ont <em>tendu le micro</em></h2>
    <p class="lead reveal">Interviews et podcasts où je raconte mon parcours, la respiration, le mental et la mer.</p>
    <div class="media-grid">
      <article class="media-card reveal">
        <div class="embed video" data-embed="https://www.youtube-nocookie.com/embed/V1ZvX-F8CbA?autoplay=1&amp;rel=0" data-title="Origin Média, entretien avec Grégory Ortiz">
          <img src="img/medias/yt-origin.webp" alt="" loading="lazy">
          <button class="embed-play" aria-label="Lire la vidéo"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg></button>
        </div>
        <div class="media-meta"><span class="kind">Vidéo · YouTube</span><h3>Apnéiste, attaque de baleine, AVC : survivre grâce au mental</h3><p>Origin Média</p></div>
      </article>
      <article class="media-card reveal">
        <div class="embed video" data-embed="https://www.youtube-nocookie.com/embed/kgQtx-jkKqg?autoplay=1&amp;rel=0" data-title="Still Point Podcast, épisode 17">
          <img src="img/medias/yt-stillpoint.webp" alt="" loading="lazy">
          <button class="embed-play" aria-label="Lire la vidéo"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg></button>
        </div>
        <div class="media-meta"><span class="kind">Vidéo · YouTube</span><h3>Respirer, plonger dans ses profondeurs, renaître à soi</h3><p>Still Point Podcast · épisode 17</p></div>
      </article>
      <article class="media-card audio reveal">
        <img class="cover" src="img/medias/in-the-air.webp" alt="" loading="lazy">
        <div class="media-meta"><span class="kind">Podcast · 61 min · octobre 2026</span><h3>La chasse sous-marine, à la frontière de l’air</h3><p>In the Air</p>
          <div class="embed audio" data-embed="https://open.spotify.com/embed/episode/730JL1DTndHAkJctj1Ofli?autoplay=1" data-height="152" data-title="In the Air, épisode avec Grégory Ortiz"><button class="btn small">▶ Écouter ici</button><a class="ext" href="https://open.spotify.com/episode/730JL1DTndHAkJctj1Ofli" target="_blank" rel="noopener">Ouvrir sur Spotify ↗</a></div>
        </div>
      </article>
      <article class="media-card audio reveal">
        <img class="cover" src="img/medias/voix-impact.webp" alt="" loading="lazy">
        <div class="media-meta"><span class="kind">Podcast · 42 min · juillet 2025</span><h3>Respiration, résilience et renaissance</h3><p>Les Voix de l’Impact</p>
          <div class="embed audio" data-embed="https://www.buzzsprout.com/2458383/17482859?client_source=small_player&amp;iframe=true" data-height="200" data-title="Les Voix de l'Impact, épisode avec Grégory Ortiz"><button class="btn small">▶ Écouter ici</button><a class="ext" href="https://www.buzzsprout.com/2458383/episodes/17482859" target="_blank" rel="noopener">Ouvrir sur Buzzsprout ↗</a></div>
        </div>
      </article>
    </div>
  </section>
''' + CONTACT + footer()
write('about.html', about)

# ------------------------------------------------------------------ COACHINGS
CFP = {'150 €': '18 000 CFP', '200 €': '24 000 CFP'}


def offer(id_, title, body, price, dur, cls='offer reveal'):
    return f'''
      <article class="{cls}" id="{id_}">
        <h3>{title}</h3>
        <div class="grow">{body}</div>
        <div class="price"><div><b>{price}</b> <span>/ {dur}</span><span class="cfp">{CFP[price]}</span></div><a class="btn teal small" href="#contact">Réserver</a></div>
      </article>'''

coaching = head('Coachings en visio et tarifs — En Profondeur',
                'Coaching de vie, respiration et relaxation, sport, apnée, pêche sous-marine, profondeur et sécurité : tous en visio avec Grégory Ortiz. Tarifs en € et CFP.') \
    + header('coaching.html') + '''
<main>
  <section class="page-head">
    <svg class="hero-waves page-waves" viewBox="0 0 1440 600" preserveAspectRatio="none" aria-hidden="true">
      <path data-wave="fill-top 60 170 2600 0"/><path data-wave="fill-top 44 120 3300 1"/><path data-wave="fill-top 30 70 4100 2"/>
    </svg>
    <p class="eyebrow reveal">Les programmes</p>
    <h1 class="emerge">Mes différents <em>coachings</em></h1>
    <p class="visio reveal"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/></svg>Tous mes coachings se font en visio</p>
    <p class="lead reveal">Je vous propose une gamme complète de services de coaching adaptés à vos besoins spécifiques, que ce soit pour améliorer votre vie personnelle, vos performances sportives ou votre sécurité en mer. Mon engagement est de vous offrir un accompagnement personnalisé et attentif, en mettant à profit mes compétences et mon expérience pour vous aider à atteindre vos objectifs. Que vous souhaitiez renforcer votre confiance en vous, optimiser votre efficacité ou explorer de nouvelles profondeurs sous-marines, je suis à votre écoute et prêt à vous guider à chaque étape de votre parcours.</p>
  </section>

  <div class="wave-band" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none"><path data-wave="line 18 60 2200 0"/><path data-wave="line 14 80 2800 1"/><path data-wave="line 22 100 3400 2"/></svg></div>
  <section style="padding-top:0">
    <div class="group-title reveal" style="margin-top:0"><h2>Vie &amp; émotions</h2><p>Pour avancer, se libérer du stress, reprendre confiance.</p></div>
    <div class="main-offers">''' \
    + offer('coaching-vie', 'Coaching de vie',
            '<p>Vous accompagner est un privilège. Mon objectif est d’être à 100 % présent pour vous, à votre écoute et prêt à vous aider dans la réalisation de vos projets. Grâce à mon coaching de vie, je vous aiderai à :</p>'
            '<ul style="margin-top:14px"><li>Clarifier vos objectifs</li><li>Prendre conscience de vos ressources</li><li>Puiser dans vos ressources des solutions bénéfiques pour vous et votre entourage</li><li>Renforcer votre confiance en vous</li><li>Augmenter votre efficacité</li></ul>',
            '150 €', 'séance d’1 h') \
    + offer('coaching-respiration', 'Coaching respiration &amp; relaxation',
            '<p>Je propose un <strong>coaching respiration ancré dans le réel</strong>, issu de mes expériences de vie, pas d’une théorie abstraite.</p>'
            '<p style="margin-top:12px">Un accompagnement concret pour <strong>reprendre le contrôle émotionnel</strong> et <strong>reprendre prise sur sa vie !</strong> Idéal pour les personnes <strong>stressées</strong>.</p>'
            '<ul style="margin-top:14px"><li>Plus d’1 heure de coaching</li><li>Un enregistrement personnalisé</li><li>En écoute illimitée</li></ul>'
            '<p style="margin-top:12px"><a href="index.html#essayer" style="color:var(--teal)">Essayer une minute de respiration guidée →</a></p>',
            '200 €', 'séance de plus d’1 h') + '''
    </div>

    <div class="group-title reveal"><h2>Sport &amp; mer</h2><p>Pour les sportifs, apnéistes et chasseurs sous-marins.</p></div>
    <div class="strip reveal">
      <figure class="photo"><img src="img/langoustes.webp" alt="Grégory en combinaison, deux langoustes à la main" loading="lazy"></figure>
      <figure class="photo"><img src="img/merou.webp" alt="Grégory sur un bateau avec un mérou rouge" loading="lazy"></figure>
      <figure class="photo"><img src="img/descente-apnee.webp" alt="Grégory en descente en apnée, palmes vers la surface, dans le grand bleu" loading="lazy"></figure>
    </div>
    <div class="offers-sm">''' \
    + offer('coaching-sportif', 'Coaching sportif',
            '<p>Je propose un accompagnement personnalisé pour divers sports, y compris la boxe et les Ironman. En plus de l’apnée et de la pêche sous-marine, j’accompagne d’autres sportifs dans l’atteinte de leurs objectifs.</p>',
            '150 €', 'séance') \
    + offer('coaching-peche', 'Coaching pêche sous-marine',
            '<p>J’offre un coaching spécialisé pour la pêche sous-marine, adapté à tous les niveaux, pour améliorer vos compétences et votre sécurité en mer.</p>',
            '150 €', 'séance') \
    + offer('coaching-apnee', 'Coaching apnée',
            '<p>Mon coaching apnée est conçu pour vous aider à améliorer votre capacité pulmonaire, votre endurance et votre sécurité lors de la plongée en apnée.</p>',
            '150 €', 'séance') \
    + offer('coaching-profondeur', 'Coaching gagner en profondeur',
            '<p>Coaching spécialisé pour améliorer votre capacité à plonger plus en profondeur en toute sécurité.</p>',
            '150 €', 'séance d’1 h') \
    + offer('coaching-securite', 'Coaching sécurité',
            '<p>Je propose un coaching crucial pour vous apprendre les meilleures pratiques de sécurité sous l’eau et éviter les risques potentiels de la plongée.</p>',
            '150 €', 'séance d’1 h') + '''
    </div>
    <p class="lead reveal" style="margin-top:60px">Pour toute information supplémentaire ou pour réserver une séance, contactez-moi. Je suis impatient de vous accompagner dans vos projets et de vous aider à atteindre vos objectifs !</p>
  </section>
''' + CONTACT + footer()
write('coaching.html', coaching)

# ------------------------------------------------------------------ TÉMOIGNAGES
def tcard(name, detail, hl, paras):
    body = ''.join(f'<p>{p}</p>' for p in paras)
    return f'''
      <article class="tcard reveal">
        <span class="q" aria-hidden="true">“</span>
        <p class="hl">{hl}</p>{body}
        <footer><b>{name}</b><span>{detail}</span></footer>
      </article>'''

T = [
    tcard('Léo P.', 'Programme de coaching',
          'Après chaque échange, je me sentais toujours soulagé et en confiance.',
          ['J’ai souscrit à un programme de coaching de Greg alors que je traversais une mauvaise passe totale, c’est-à-dire à la fois professionnelle, personnelle et relationnelle. Greg m’a d’abord aidé à clarifier la situation, à démêler le nœud de difficultés auquel je faisais face et qui me paralysait.',
           'Par la suite, Greg m’a accompagné pendant plusieurs semaines, au travers de séances de coaching et d’exercices à réaliser en autonomie. Grâce à son empathie exceptionnelle, Greg cerne rapidement et « au plus près » les demandes et difficultés de ses interlocuteurs. Son approche est très complète et repose sur une variété de méthodes qu’il ajuste continuellement en fonction des résultats obtenus.',
           'Après chaque échange, je me sentais toujours soulagé et en confiance, un sentiment que j’ai pu conserver après la fin du programme.']),
    tcard('Laure', 'Respiration · 3 mois',
          'Je remercie Grégory pour ces 3 mois qui ont changé ma façon de vivre !',
          ['J’ai consulté Grégory car j’avais tout le haut de mon corps verrouillé : cou, épaules coincées, dos recroquevillé. L’ostéopathe régulièrement me permettait de débloquer mon corps, mais cela revenait régulièrement.',
           'Grâce à Grégory j’ai pris conscience du fait que je ne respirais pas. Par les exercices respiratoires qu’il m’a conseillés j’ai repris vie. Il me suffisait juste de forcer ma respiration régulièrement dans la journée. J’ai facilement dès le lendemain mis en place de petits rituels.',
           'Un an après je continue à réaliser mes exercices car j’en vois les bénéfices au quotidien. Je fais circuler et je sens la circulation, ce qui m’a permis de reprendre le contrôle de mon corps et de ma vie. Ce fut un véritable cadeau.',
           'Nous avons commencé par cela et un nouveau chemin a pu s’ouvrir. Nous avons pu travailler sur mes projets, comment y aboutir et surtout me confronter aux obstacles que j’imaginais, à mon fonctionnement d’autosabotage et la mise en place par réflexe des armes pour pouvoir les repérer et les rejeter.']),
    tcard('Anonyme', 'Kinésithérapeute',
          'Je me suis sentie comprise et écoutée comme jamais auparavant.',
          ['Je recommande Greg sans hésitation à quiconque cherche un coach, que ce soit pour du développement physique (sportif), émotionnel ou pour trouver la réponse à une problématique précise. Je suis kinésithérapeute, mère de trois enfants, et suite à un divorce récent, avais décidé de quitter mon poste de cadre pour me lancer dans un nouveau projet professionnel.',
           'En tant que kiné spécialisée en soins palliatifs, je suis habituée à avoir des conversations difficiles avec mes patients et leurs familles. J’ai été impressionnée par les compétences de Greg. Il est capable d’une écoute exceptionnellement attentive, professionnelle, sans jugement, qui met immédiatement à l’aise.',
           'En outre, Greg a su utiliser de multiples outils qui m’ont aidée à avancer dans les problématiques auxquelles je faisais face, là où mon autre coach avait échoué. J’ai eu des séances de coaching auparavant, et bien que gentille, ma coach n’avait pas su trouver les moyens de me faire avancer. Greg m’a permis de clarifier mon projet, identifier les obstacles et trouver des moyens d’y faire face, non sans me donner des devoirs à faire… qui continuent, un an après, à m’aider pour surmonter les obstacles de la vie de tous les jours.',
           'Greg est passionné et possède un talent inné et unique pour guider ses clients vers leur but. Je referais des séances dans le futur sans hésitation.']),
    tcard('Bénédicte', 'Coaching de vie',
          'Un coach sportif et un coach de vie exceptionnel.',
          ['Gregory allie dans ses accompagnements une connexion à l’autre d’une grande puissance, une compréhension en finesse des systèmes relationnels et une capacité à questionner avec bienveillance les modes de fonctionnement, les croyances limitantes, les comportements contre-productifs : ce cocktail ouvre la possibilité d’une remise en question en douceur qui permet d’avancer et de sortir des angles morts, dans le respect des choix de vie de chacun.',
           'Sa grande capacité d’empathie, son expérience de sportif de haut niveau ainsi que sa très grande maîtrise des fonctionnements physiologiques en font un coach sportif et un coach de vie exceptionnel.']),
    tcard('Bruno', 'Préparation Ironman',
          'Au fil du temps, les zones de doutes se sont estompées et j’ai pu aborder cette épreuve de façon plus apaisée et confiante.',
          ['J’ai eu la chance de pouvoir bénéficier du coaching de Greg pour la préparation de mon premier Ironman. Je n’avais jusque-là jamais exploré les apports du coaching mental. Je dois dire que Greg, grâce à son écoute et à son questionnement, a su me projeter dans les situations de l’épreuve en mettant en avant les zones d’incertitude.',
           'Pour chacune de ces situations, Greg a su me proposer des solutions afin de lever les doutes. Je me suis très facilement laissé accompagner par Greg qui a su très grandement augmenter ma confiance dans mes capacités à relever ce défi. Entre chaque rendez-vous de coaching, j’ai pu tester et valider les propositions de Greg.',
           'Je garde bien évidemment un super souvenir du coaching de Greg qui apporte un super complément très utile à une préparation physique.']),
    tcard('Chloé', 'Coaching · 5 mois',
          'Son accompagnement m’a permis d’avoir des clefs que j’utilise encore 3 ans après.',
          ['J’ai eu la chance d’être accompagnée par Grégory pour un coaching qui a duré 5 mois. Il est très à l’écoute, disponible et réactif ! Et super sympa ! Il m’a permis d’affronter et résoudre le problème majeur pour lequel je l’ai contacté. Il a su me pousser en avant et me rassurer quand je doutais.',
           'J’ai été très bien suivie tout au long de cette remise en question et j’en suis ressortie grandie ! Si vous souhaitez effectuer un coaching alors foncez ! N’hésitez pas à contacter Grégory !']),
    tcard('Patrick Guinier', '70 ans',
          'Il m’a permis de remettre mes propres pendules, horloges, montres, bio-psycho-logiques à l’heure.',
          ['Client de Grégory Ortiz (GO) et heureux de l’être. Mon expérience de coaching avec GO m’a permis de « remettre mon horloge à l’heure ».',
           'Je connais ce personnage depuis les années 2010, rencontre bénéfique, nous partagions chacun une forme de passion pour le milieu naturel de la mer ! Confronté aux épreuves de la vie et aux conflits psychologiques, il m’a permis de régler mes pendules grâce à son écoute, ses analyses, conseils et ses exercices.',
           'Son passé et présent d’homme des profondeurs lui confère un calme et une maîtrise qu’il transmet par son approche, sa méthode et ses objectifs précis et facilement réalisables. Je pourrais être beaucoup plus dithyrambique mais en fait le mieux c’est de lui faire confiance.']),
    tcard('Brigitte', 'Respiration · méditation · coaching · 1 an',
          'Il m’a redonné le sourire, l’envie de vivre, l’envie de me dépasser.',
          ['Ma rencontre avec Greg remonte au mois d’avril 2013 à Mayotte, où il « vivait » de ses magnifiques prises de poissons 😍 Là, j’ai été « submergée » par cette passion de l’apnée, de la pêche sous-marine, du respect ; nous avons eu des conversations passionnantes…',
           'Puis, nous ne nous sommes jamais vraiment perdus de vue. Dans le courant du mois de septembre 2025, une période où, psychologiquement et physiquement, j’étais au plus mal, pour de tristes raisons, il m’a proposé tout d’abord des séances d’apprentissage à la respiration… à la méditation… et des séances de coaching, à raison de 2 séances par semaine, sans interruption du mois de septembre au mois de septembre. Il…',
           'M’a redonné le sourire,<br>l’envie de vivre,<br>l’envie de me dépasser,<br>d’aller plus loin,<br>de sortir de ce puits<br>où je m’étais lentement laissée glisser…',
           'Greg, c’est<br>le naturel,<br>la joie de vivre,<br>le bonheur,<br>la chaleur du cœur,<br>le combat,<br>ne jamais lâcher,<br>surtout<br>RESPIRER EN CONSCIENCE<br>AVEC RECONNAISSANCE<br>ET BÉATITUDE<br>ET SOURIRE.',
           'GREG, C’EST LA VIE INCARNÉE.<br>Tenir, mais ne pas courir, monter les marches<br>lentement mais sûrement.<br>C’est l’AMI par excellence,<br>celui dont tout le monde rêve.<br>Moi, il m’a trouvée,<br>quelle chance !<br>Il m’a redonné<br>CONFIANCE EN MOI.<br>J’ai réappris à…<br>REVIVRE. MERCI GREG.',
           'Quant à l’apnée, je me suis un petit peu testée : quelle patience, quelle énergie, quel acharnement ! Je suis arrivée, au bout de la 2<sup>e</sup> séance, à 2 min 16. Une réjouissance formidable, quel bonheur.',
           'Greg, nous avons partagé bien des moments, et lorsque je pense à TOI, je vois ta « bouille » toujours souriante, bienveillante, accueillante… Il n’y a pas assez de mots pour te décrire. Merci mille fois et plus encore pour tout ce que tu m’as accordé et apporté, je t’envoie du bonheur par nuées de papillons 🦋 🦋 🦋 🦋 🦋 🦋 🦋']),
]

VID_BASE = 'https://enprofondeur.fr/wp-content/uploads/2024/07/'
temoignages = head('Témoignages de coaching — Grégory Ortiz | En Profondeur',
                   'Ils racontent leur accompagnement avec Grégory Ortiz : coaching de vie, respiration, préparation Ironman. 8 témoignages écrits et 4 en vidéo.') \
    + header('temoignages.html') + f'''
<main>
  <section class="page-head">
    <svg class="hero-waves page-waves" viewBox="0 0 1440 600" preserveAspectRatio="none" aria-hidden="true">
      <path data-wave="fill-top 60 170 2600 0"/><path data-wave="fill-top 44 120 3300 1"/><path data-wave="fill-top 30 70 4100 2"/>
    </svg>
    <p class="eyebrow reveal">Ils vous parlent de leur expérience</p>
    <h1 class="emerge">Ils <em>témoignent…</em></h1>
    <p class="lead reveal">Huit personnes accompagnées racontent avec leurs mots ce que le coaching a changé pour elles.</p>
  </section>

  <div class="wave-band" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none"><path data-wave="line 18 60 2200 0"/><path data-wave="line 14 80 2800 1"/><path data-wave="line 22 100 3400 2"/></svg></div>
  <section style="padding-top:0">
    <div class="tgrid">{''.join(T)}
    </div>
  </section>

  <section id="videos">
    <p class="eyebrow reveal">En vidéo</p>
    <h2 class="reveal">Ils en parlent <em>face caméra</em></h2>
    <div class="videos">
      <figure class="video reveal"><video controls playsinline preload="none" poster="img/video-1.webp" src="assets/video/temoignage-1.mp4"></video><figcaption><span>Témoignage vidéo</span><span>1 min 16</span></figcaption></figure>
      <figure class="video reveal"><video controls playsinline preload="none" poster="img/video-2.webp" src="assets/video/temoignage-2.mp4"></video><figcaption><span>Témoignage vidéo</span><span>6 min 57</span></figcaption></figure>
      <figure class="video reveal"><video controls playsinline preload="none" poster="img/temoignage-3.webp" src="assets/video/temoignage-3.mp4"></video><figcaption><span>Témoignage vidéo</span><span>1 min 10</span></figcaption></figure>
      <figure class="video reveal"><video controls playsinline preload="none" poster="img/temoignage-4.webp" src="assets/video/temoignage-4.mp4"></video><figcaption><span>Témoignage vidéo</span><span>5 min 01</span></figcaption></figure>
    </div>
  </section>
''' + CONTACT + footer()
write('temoignages.html', temoignages)
# ------------------------------------------------------------------ ÉVÉNEMENTS
RESA_TAHITI = 'https://www.eleutheratahiti.com/fr/contact'   # lien de réservation

ICON = {
    'prog': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M3 8c3-2 6 2 9 0s6-2 9 0"/><path d="M3 13c3-2 6 2 9 0s6-2 9 0"/><path d="M3 18c3-2 6 2 9 0s6-2 9 0"/></svg>',
    'date': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    'boat': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l2 3h14l2-3H3z"/><path d="M6 17V9h12v8"/><path d="M9 9V6h6v3"/></svg>',
    'gift': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="3" y="8" width="18" height="13" rx="1.5"/><path d="M12 8v13M3 12h18"/><path d="M12 8c-2-4-6-4-6-1.5S10 8 12 8c2 0 6 1 6-1.5S14 4 12 8z"/></svg>',
}

WAVE_TOP = '''    <svg class="hero-waves page-waves" viewBox="0 0 1440 600" preserveAspectRatio="none" aria-hidden="true">
      <path data-wave="fill-top 60 170 2600 0"/><path data-wave="fill-top 44 120 3300 1"/><path data-wave="fill-top 30 70 4100 2"/>
    </svg>'''
WAVE_BAND = '''  <div class="wave-band" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none"><path data-wave="line 18 60 2200 0"/><path data-wave="line 14 80 2800 1"/><path data-wave="line 22 100 3400 2"/></svg></div>
'''

evenements = head('Stage d’apnée à Tahiti — Tahiti Freediving Experience',
                  "Une journée d’apnée en mer à Tahiti avec Grégory Ortiz : respiration, technique et mental. 6 participants maximum, 49 000 F CFP tout compris.") \
    + header('evenements.html') + f'''
<main>
  <section class="page-head">
{WAVE_TOP}
    <p class="eyebrow reveal">Stages &amp; journées</p>
    <h1 class="emerge">Les prochains <em>événements</em></h1>
    <p class="lead reveal">Des expériences en mer pour vivre l’apnée autrement : respiration, calme intérieur et dépassement de soi.</p>
  </section>
{WAVE_BAND}  <section class="event" id="tahiti-freediving">
    <div class="event-grid">
      <div class="event-flyer reveal">
        <a href="img/evenements/tahiti-freediving-experience.webp" target="_blank" rel="noopener" class="flyer" aria-label="Voir le flyer en grand">
          <img src="img/evenements/tahiti-freediving-experience.webp" alt="Flyer Tahiti Freediving Experience" width="750" height="1059" loading="lazy">
        </a>
        <span class="flyer-hint">Cliquer pour agrandir</span>
        <a class="fb-video" href="https://www.facebook.com/share/v/19hrfFANev/" target="_blank" rel="noopener" aria-label="Voir sur Facebook l'émission « Les invités de Radio 1 » avec Grégory Ortiz (nouvel onglet)">
          <span class="fb-thumb"><img src="img/evenements/video-facebook.webp" alt="Grégory Ortiz invité de Radio 1 Tahiti" loading="lazy"><span class="fb-play"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg></span></span>
          <span class="fb-label"><svg class="fb-logo" width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path fill="#0866FF" d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg><span><b>Les invités de Radio 1</b><small>Voir la vidéo sur Facebook ↗</small></span></span>
        </a>
      </div>
      <div class="event-body">
        <p class="eyebrow reveal">Stage d’apnée · Tahiti</p>
        <h2 class="reveal">Tahiti Freediving <em>Experience</em></h2>
        <p class="event-q reveal">Et si vous appreniez à respirer autrement ?</p>
        <p class="lead reveal">Une journée d’immersion pour explorer l’apnée, le calme intérieur et vos sensations.</p>
        <div class="event-badges reveal"><span class="badge"><b>6</b> participants max</span><span class="badge">Dès 16 ans</span><span class="badge">Niveau 1 de plongée ou aisance aquatique</span></div>

        <div class="event-coach reveal">
          <img src="img/sourire.webp" alt="" width="370" height="370">
          <div><b>Encadré par Grégory Ortiz</b>
            <ul><li>40 ans de passion</li><li>3 championnats du monde</li><li>Coaching mental et respiratoire</li></ul></div>
        </div>

        <div class="event-info">
          <div class="info reveal"><span class="ico">{ICON['prog']}</span><div><b>Au programme</b><p>Respiration · technique · mental.<br>2 séances d’apnée sur câble en mer, à bord du navire <i>Discovery</i>.</p></div></div>
          <div class="info reveal"><span class="ico">{ICON['date']}</span><div><b>Dates</b><p>Une journée au choix :</p>
            <div class="dates"><span><em>Décembre 2026</em>5 · 6 · 19 · 20</span><span><em>Janvier 2027</em>9 · 10 · 23 · 24</span><span><em>Février 2027</em>6 · 7 · 20 · 21</span></div></div></div>
          <div class="info reveal"><span class="ico">{ICON['boat']}</span><div><b>Tout compris</b><p>Repas, boissons, matériel complet (PMT, lestage, combinaison).</p></div></div>
          <div class="info reveal"><span class="ico">{ICON['gift']}</span><div><b>Bonus offert</b><p>1 h de coaching privé en visio avec Grégory Ortiz (valeur 21 500 F CFP).</p></div></div>
        </div>

        <div class="event-price reveal">
          <div><b>49 000 F CFP</b><span>/ personne, tout compris</span></div>
          <a class="btn teal big" href="{RESA_TAHITI}" target="_blank" rel="noopener">Réservez votre journée ↗</a>
        </div>
        <p class="event-org reveal">Organisé avec <b>Tahiti Diving Center</b> · <a href="https://www.eleutheratahiti.com" target="_blank" rel="noopener">eleutheratahiti.com</a> · <a href="mailto:contact@eleutheratahiti.com">contact@eleutheratahiti.com</a> · <a href="tel:+68987776568">87 77 65 68</a></p>
      </div>
    </div>
  </section>
''' + CONTACT + footer()
write('evenements.html', evenements)

# ------------------------------------------------------------------ MENTIONS LÉGALES
MAJ_MENTIONS = '1er décembre 2026'

mentions = head('Mentions légales — En Profondeur',
                'Mentions légales du site En Profondeur : éditeur, hébergeur, propriété intellectuelle et données personnelles.') \
    + header('mentions-legales.html') + f'''
<main>
  <section class="page-head">
{WAVE_TOP}
    <p class="eyebrow reveal">Informations légales</p>
    <h1 class="emerge">Mentions <em>légales</em></h1>
    <p class="lead reveal">Dernière mise à jour : {MAJ_MENTIONS}.</p>
  </section>
{WAVE_BAND}  <section class="legal-page">

    <article class="legal-block reveal">
      <h2>Éditeur du site</h2>
      <dl>
        <dt>Nom</dt><dd>Grégory Ortiz</dd>
        <dt>Statut</dt><dd>Entrepreneur individuel (personne physique)</dd>
        <dt>N° TAHITI</dt><dd>H10282 — établissement 001</dd>
        <dt>Activités</dt><dd>Formation continue d’adultes (8559A) · Autres enseignements (8559B)</dd>
        <dt>Adresse</dt><dd>Punaauia, Tahiti, Polynésie française</dd>
        <dt>Courriel</dt><dd><a href="{MAIL[0]}">{MAIL[1]}</a></dd>
        <dt>Téléphone</dt><dd><a href="{TEL[0]}">{TEL[1]}</a> (France)<br><a href="{TEL_PF[0]}">{TEL_PF[1]}</a> (Tahiti)</dd>
        <dt>Directeur de la publication</dt><dd>Grégory Ortiz</dd>
      </dl>
    </article>

    <article class="legal-block reveal">
      <h2>Hébergement</h2>
      <dl>
        <dt>Hébergeur</dt><dd>Hostinger International Ltd.</dd>
        <dt>Adresse</dt><dd>61 Lordou Vironos Street, 6023 Larnaca, Chypre</dd>
        <dt>Site</dt><dd><a href="https://www.hostinger.fr" target="_blank" rel="noopener">www.hostinger.fr</a></dd>
      </dl>
    </article>

    <article class="legal-block reveal">
      <h2>Conception et réalisation</h2>
      <p>Site conçu et réalisé par Mimi.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Nature des prestations</h2>
      <p>Les accompagnements proposés (coaching de vie, coaching respiratoire, coaching sportif, apnée, pêche sous-marine, sécurité) sont des prestations de coaching et de formation. Ils ne constituent ni un acte médical, ni une psychothérapie, et ne remplacent pas l’avis d’un médecin ou d’un professionnel de santé.</p>
      <p>La pratique de l’apnée comporte des risques : elle ne doit jamais se faire seul et suppose l’absence de contre-indication médicale. Les exercices de respiration présentés sur ce site, dont la respiration guidée de la page d’accueil, sont à pratiquer assis ou allongé, hors de l’eau, et à interrompre en cas de malaise.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Propriété intellectuelle</h2>
      <p>L’ensemble du contenu de ce site (textes, photographies, vidéos, mise en page, éléments graphiques) est la propriété de Grégory Ortiz ou est utilisé avec l’autorisation de ses auteurs. Toute reproduction, représentation ou diffusion, totale ou partielle, sans autorisation écrite préalable est interdite.</p>
      <p>Les témoignages écrits et vidéo sont publiés avec l’accord des personnes concernées. Les contenus des médias présentés sur la page « Qui suis-je » (vidéos YouTube et podcasts) restent la propriété de leurs éditeurs respectifs.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Données personnelles</h2>
      <p>Ce site ne comporte aucun formulaire et ne collecte aucune donnée personnelle de manière automatique. Si vous contactez Grégory Ortiz par courriel ou par téléphone, les informations que vous transmettez sont utilisées uniquement pour répondre à votre demande et organiser l’accompagnement ; elles ne sont ni vendues ni cédées à des tiers.</p>
      <p>Conformément à la loi n° 78-17 du 6 janvier 1978 relative à l’informatique, aux fichiers et aux libertés, et, le cas échéant, au règlement européen sur la protection des données (RGPD), vous disposez d’un droit d’accès, de rectification et de suppression des données vous concernant. Pour l’exercer, écrivez à <a href="{MAIL[0]}">{MAIL[1]}</a>.</p>
      <p>Comme tout hébergeur, Hostinger peut enregistrer des données techniques de connexion (adresse IP, date et heure, pages consultées) à des fins de sécurité et de bon fonctionnement du service.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Cookies et services tiers</h2>
      <p>Ce site ne dépose aucun cookie et n’utilise aucun outil de mesure d’audience.</p>
      <p>Les vidéos YouTube et les podcasts Spotify et Buzzsprout ne sont chargés que si vous cliquez pour les lancer. Ces services peuvent alors déposer leurs propres cookies, selon leurs politiques de confidentialité. Les vidéos YouTube sont intégrées en mode « confidentialité renforcée » (youtube-nocookie.com). Le bouton « Réservez votre journée » de la page Événements mène au site de l’organisateur, Eleuthera Tahiti, qui est seul responsable de ses propres traitements de données.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Responsabilité</h2>
      <p>Les informations publiées sur ce site (tarifs, dates, contenus des accompagnements) sont données à titre indicatif et peuvent être modifiées à tout moment. Grégory Ortiz s’efforce d’en assurer l’exactitude mais ne peut être tenu responsable d’éventuelles erreurs ou omissions, ni du contenu des sites externes vers lesquels renvoient des liens.</p>
    </article>

    <article class="legal-block reveal">
      <h2>Droit applicable</h2>
      <p>Le présent site et ses mentions légales sont soumis au droit applicable en Polynésie française et, à défaut, au droit français.</p>
    </article>
  </section>
''' + CONTACT + footer()
write('mentions-legales.html', mentions)

# ------------------------------------------------------------------ PAGE 404
page404 = head('Page introuvable — En Profondeur', 'Cette page n’existe pas ou a été déplacée.') \
    + header('404.html') + f'''
<main>
  <section class="page-head" style="min-height:70vh">
{WAVE_TOP}
    <p class="eyebrow reveal">Erreur 404</p>
    <h1 class="emerge">Trop <em>profond…</em></h1>
    <p class="lead reveal">Cette page n’existe pas, ou elle a été déplacée lors de la refonte du site. Remontez à la surface :</p>
    <div class="ctas reveal" style="margin-top:28px">
      <a class="btn teal" href="/">Revenir à l’accueil</a>
      <a class="btn" href="/coaching.html">Voir les coachings</a>
    </div>
  </section>
''' + footer()
# chemins absolus : la page 404 est servie à n'importe quelle adresse (ex. /about/vieux-lien)
page404 = page404.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/') \
                 .replace('href="img/', 'href="/img/').replace('src="img/', 'src="/img/')
for _f in [p for p, _ in PAGES] + ['mentions-legales.html']:
    page404 = page404.replace(f'href="{_f}"', f'href="/{_f}"')
write('404.html', page404)

# ------------------------------------------------------------------ FICHIERS DE PRODUCTION
if not MAQUETTE:
    import datetime
    today = datetime.date.today().isoformat()
    urls = [('/', '1.0'), ('/about.html', '0.9'), ('/coaching.html', '0.9'), ('/temoignages.html', '0.8'),
            ('/evenements.html', '0.8'), ('/mentions-legales.html', '0.3')]
    with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u, prio in urls:
            f.write(f'  <url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod><priority>{prio}</priority></url>\n')
        f.write('</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(f'User-agent: *\nAllow: /\nDisallow: /maquettes/\nDisallow: /medias/\nDisallow: /outils/\n\nSitemap: {BASE}/sitemap.xml\n')
    with open(os.path.join(OUT, '.htaccess'), 'w', encoding='utf-8') as f:
        f.write('''# En Profondeur — configuration de production (enprofondeur.fr)
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
  RewriteEngine On

  # Une seule adresse : https, sans « www »
  RewriteCond %{HTTPS} off [OR]
  RewriteCond %{HTTP_HOST} ^www\\. [NC]
  RewriteRule ^ https://enprofondeur.fr%{REQUEST_URI} [L,R=301]

  # Anciennes pages WordPress -> nouvelles pages (conserve le référencement)
  RewriteRule ^about/?$ /about.html [L,R=301]
  RewriteRule ^coaching/?$ /coaching.html [L,R=301]
  RewriteRule ^temoignages/?$ /temoignages.html [L,R=301]
  RewriteRule ^contact/?$ /#contact [L,R=301,NE]

  # Restes de WordPress : signalés comme supprimés définitivement
  RewriteRule ^(feed|comments/feed|wp-admin|wp-login\\.php|wp-json|xmlrpc\\.php|wp-content|wp-includes)(/.*)?$ - [G,L]

  # Jamais servis en ligne
  RewriteRule ^(\\.git|maquettes|medias|outils|\\.hostinger)(/.*)?$ - [R=404,L]
</IfModule>

<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  <FilesMatch "\\.html$">
    Header set Cache-Control "no-cache, must-revalidate"
  </FilesMatch>
  <FilesMatch "\\.(css|js|webp|png|jpg|svg|mp4)$">
    Header set Cache-Control "public, max-age=31536000"
  </FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml text/plain
</IfModule>
''')

print('ok', OUT, 'maquette' if MAQUETTE else 'production')
