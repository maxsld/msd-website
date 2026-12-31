#!/usr/bin/env python3
"""Pages secteur et pages d'offres de la V2, construites sur le modèle de l'accueil V2 (lab/home-v2).

Appelé par lab/v2-build.py. Pour chaque secteur de data/sectors.json :
- gabarit : la page lab/home-v2/index.html (styles, en-tête, menu, pied de page, scripts) ;
- en-tête SEO (title, description, canonical, hreflang, Open Graph, données structurées) :
  celui de la page secteur en ligne ;
- contenu : hero et logos clients, les blocs « story » du secteur (texte et photo), les groupes
  de cartes du secteur, puis les sections communes de l'accueil (chiffres, comparatif, avis Merz,
  process, tarifs, avis), la FAQ du secteur et la réservation Cal.com.
Écrit lab/v2/<secteur>/index.html (pages de test en noindex).
"""
import html as H
import json
import os
import re

from v2_film import film_section

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.join(ROOT, 'lab', 'home-v2', 'index.html')
OUT = os.path.join(ROOT, 'lab', 'v2')

EXTRA_CSS = '''
/* ---- pages secteur (lab/v2_sectors.py) ---- */
.eco2--rev .eco2__img { order: 2; }
.eco2__body .eco2__lead + .eco2__lead { margin-top: 14px; }
.eco2__body a, .sec__intro a, .sec__outro a, .faqk details a { color: var(--fg); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
.sec__intro + .sec__intro { margin-top: 8px; }
.sec__outro { margin: 28px 0 0; max-width: 720px; color: var(--muted); font-size: 15px; line-height: 24px; }
.works--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.scards { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; }
.scard { background: var(--card); padding: 24px; display: flex; flex-direction: column; gap: 10px; min-height: 220px; color: var(--fg); }
.sec--white .scard { background: var(--bg); }
.scard__num { font-size: 13px; color: var(--muted); }
.scard p { margin: 0; flex: 1; }
.scard__foot { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 12px; font-size: 14px; font-weight: 600; }
a.scard:hover .square-btn { background: #000; }
div.scard .scard__foot { display: none; }
@media (min-width: 1100px) { .scards--5 { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; } .scards--5 .scard { padding: 20px; } }
.faqk details ul, .faqk details ol { margin: 0; padding: 0 16px 20px 34px; font-size: 14px; line-height: 22px; color: var(--muted); }
.faqk details p + p { padding-top: 0; }
/* ---- pages ville : section après le hero (city_intro) ---- */
.cintro .split-head { margin-bottom: 32px; }
.ccards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.ccard { background: var(--card); padding: 24px 24px 28px; display: flex; flex-direction: column; gap: 12px; }
.ccard__top { display: flex; justify-content: space-between; gap: 12px; font-size: 13px; line-height: 18px; color: var(--muted); }
.ccard .h3 { margin: 4px 0 0; }
.ccard p { margin: 0; font-size: 15px; line-height: 24px; color: var(--muted); }
.ccard a { color: var(--fg); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
.cband { margin-top: 16px; background: var(--fg); color: var(--dark-fg, #efefef); padding: 32px; display: flex; align-items: center; justify-content: space-between; gap: 24px 48px; flex-wrap: wrap; }
.cband .h3 { margin: 0 0 6px; color: inherit; }
.cband p { margin: 0; font-size: 15px; line-height: 24px; color: var(--dark-muted, #a3a3a3); max-width: 560px; }
.cband__btns { display: flex; gap: 10px; flex-wrap: wrap; }
.cfocus { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 32px 72px; align-items: start; }
.cfocus .eco2__lead { margin: 0; }
.cfocus .eco2__lead + .eco2__lead { margin-top: 14px; }
.cfocus .h2 { margin-bottom: 20px; }
.cfocus__nav-label { font-size: 13px; line-height: 18px; color: var(--muted); padding-bottom: 12px; border-bottom: 1px solid var(--divider); }
.cfocus__links a { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 16px 0; border-bottom: 1px solid var(--divider); font-size: 15px; line-height: 22px; font-weight: 600; color: var(--fg); }
.cfocus__links a i { font-size: 12px; color: var(--muted); transition: transform .15s ease, color .15s ease; }
.cfocus__links a:hover i, .cfocus__links a:focus-visible i { transform: translateX(3px); color: var(--fg); }
@media (max-width: 900px) {
  .ccards, .cfocus { grid-template-columns: minmax(0, 1fr); }
  .cband { padding: 24px; }
  .cband__btns, .cband__btns .btn { width: 100%; }
}
/* ---- pages métier : sections après le hero (metier_*) ---- */
.mstory__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 48px 72px; align-items: center; }
.mstory--rev .mstory__art { order: -1; }
.mstory__body .h2 { margin-bottom: 20px; }
.mstory__body .eco2__lead { margin: 0; }
.mstory__body .eco2__lead + .eco2__lead { margin-top: 14px; }
.mstory__body a { color: var(--fg); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
.mstory__art { position: relative; padding: 28px 0 40px; }
.msite { background: var(--card); box-shadow: 0 0 0 1px var(--divider); font-size: 12px; line-height: 16px; color: var(--fg); }
.sec--white .msite { box-shadow: 0 0 0 1px var(--divider), 0 30px 60px -40px rgba(0,0,0,.35); }
.msite__bar { display: flex; align-items: center; gap: 6px; padding: 10px 12px; border-bottom: 1px solid var(--divider); }
.msite__bar i { width: 8px; height: 8px; background: var(--divider); display: block; }
.msite__bar span { margin-left: 10px; flex: 1; max-width: 260px; padding: 4px 10px; background: var(--bg); color: var(--muted); font-size: 11px; line-height: 14px; }
.msite__nav { display: flex; align-items: center; gap: 16px; padding: 14px 20px; }
.msite__nav b { font-weight: 600; font-size: 13px; }
.msite__links { display: flex; gap: 10px; margin-left: auto; }
.msite__links i { display: block; width: 34px; height: 5px; background: var(--divider); }
.msite__cta, .msite__btn { display: inline-block; background: var(--fg); color: var(--bg); padding: 7px 12px; font-size: 11px; line-height: 14px; white-space: nowrap; }
.msite__hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, .9fr); gap: 0; min-height: 260px; }
.msite__txt { padding: 28px 20px 28px 20px; display: flex; flex-direction: column; justify-content: center; gap: 12px; }
.msite__txt strong { font-size: 22px; line-height: 26px; font-weight: 600; letter-spacing: -0.4px; }
.msite__txt p { margin: 0; color: var(--muted); font-size: 12px; line-height: 18px; }
.msite__txt .msite__btn { align-self: flex-start; margin-top: 4px; }
.msite__img { position: relative; overflow: hidden; background: var(--bg); }
.msite__img img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: grayscale(1) contrast(1.05); }
.msite__rows { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; padding: 16px 20px 20px; border-top: 1px solid var(--divider); }
.msite__rows i { display: block; height: 42px; background: var(--bg); }
.mrdv { position: absolute; left: -28px; bottom: 0; width: 230px; background: var(--card); box-shadow: 0 0 0 1px var(--divider), 0 24px 48px -28px rgba(0,0,0,.35); padding: 16px; font-size: 12px; line-height: 16px; }
.mrdv b { display: block; font-weight: 600; margin-bottom: 12px; }
.mrdv__slots { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; margin-bottom: 12px; }
.mrdv__slots i { display: block; height: 24px; box-shadow: inset 0 0 0 1px var(--divider); }
.mrdv__slots i.on { background: var(--fg); box-shadow: none; }
.mrdv__btn { display: block; text-align: center; background: var(--fg); color: var(--bg); padding: 8px; font-size: 11px; }
.mtoast { position: absolute; right: -16px; top: 0; display: flex; align-items: center; gap: 8px; background: var(--fg); color: var(--bg); padding: 10px 14px; font-size: 12px; line-height: 16px; }
.mtoast i { font-size: 11px; }
.mserp { background: var(--card); box-shadow: 0 0 0 1px var(--divider); padding: 20px; font-size: 12px; line-height: 18px; }
.sec--white .mserp { box-shadow: 0 0 0 1px var(--divider), 0 30px 60px -40px rgba(0,0,0,.35); }
.mserp__q { display: flex; align-items: center; gap: 10px; padding: 12px 16px; box-shadow: inset 0 0 0 1px var(--divider); font-size: 14px; line-height: 20px; margin-bottom: 18px; }
.mserp__q i { color: var(--muted); font-size: 13px; }
.mserp__tabs { display: flex; gap: 18px; padding-bottom: 10px; margin-bottom: 16px; border-bottom: 1px solid var(--divider); color: var(--muted); font-size: 11px; }
.mserp__tabs span:first-child { color: var(--fg); box-shadow: 0 11px 0 -9px var(--fg); }
.mserp__ghost { padding: 12px 0; }
.mserp__ghost i { display: block; height: 6px; background: var(--bg); margin-bottom: 8px; }
.mserp__ghost i:nth-child(1) { width: 30%; } .mserp__ghost i:nth-child(2) { width: 62%; height: 9px; } .mserp__ghost i:nth-child(3) { width: 88%; margin-bottom: 0; }
.mserp__hit { margin: 4px -12px; padding: 14px 12px; box-shadow: inset 0 0 0 1px var(--fg); }
.mserp__site { display: flex; align-items: center; gap: 8px; color: var(--muted); font-size: 11px; line-height: 14px; }
.mserp__site b { width: 18px; height: 18px; display: grid; place-items: center; background: var(--fg); color: var(--bg); font-size: 10px; font-weight: 600; }
.mserp__title { display: block; margin: 6px 0 4px; font-size: 16px; line-height: 22px; font-weight: 600; }
.mserp__hit p { margin: 0; color: var(--muted); }
.mserp__funnel { margin-top: 18px; padding-top: 16px; border-top: 1px solid var(--divider); display: grid; gap: 6px; }
.mserp__funnel div { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr); align-items: center; gap: 12px; font-size: 11px; line-height: 14px; color: var(--muted); }
.mserp__funnel span { display: block; height: 8px; }
.mserp__funnel b { display: block; height: 8px; background: var(--fg); }
.mserp__funnel em { font-style: normal; }
.mrules { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 32px; }
.mrule { border-top: 1px solid var(--fg); padding-top: 20px; display: flex; flex-direction: column; gap: 10px; }
.mrule__n { font-size: 44px; line-height: 48px; font-weight: 300; letter-spacing: -1.5px; color: var(--fg); margin-bottom: 12px; }
.mrule .h3 { margin: 0; }
.mrule p { margin: 0; font-size: 15px; line-height: 24px; color: var(--muted); }
.mpages { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
.mpage { background: var(--bg); display: flex; flex-direction: column; }
.sec:not(.sec--white) .mpage { background: var(--card); }
.mpage__wf { aspect-ratio: 16 / 11; margin: 16px 16px 0; background: var(--card); box-shadow: inset 0 0 0 1px var(--divider); padding: 14px; display: flex; flex-direction: column; gap: 7px; overflow: hidden; }
.sec:not(.sec--white) .mpage__wf { background: var(--bg); box-shadow: none; }
.mpage__wf i { display: block; height: 6px; background: var(--divider); flex: none; }
.mpage__wf i.t { height: 10px; width: 55%; background: var(--fg); }
.mpage__wf i.w { width: 80%; } .mpage__wf i.s { width: 45%; }
.mpage__wf i.b { width: 38%; height: 16px; background: var(--fg); margin-top: auto; }
.mpage__wf .r { display: flex; gap: 7px; flex: 1; }
.mpage__wf .r > span { flex: 1; box-shadow: inset 0 0 0 1px var(--divider); display: flex; flex-direction: column; gap: 5px; padding: 7px; }
.mpage__wf .r > span > em { display: block; aspect-ratio: 1; background: var(--divider); }
.mpage__wf .r > span > i { height: 4px; }
.mpage__wf .row { display: flex; justify-content: space-between; align-items: center; padding: 6px 0; border-bottom: 1px solid var(--divider); }
.mpage__wf .row i { width: 40%; height: 5px; } .mpage__wf .row i:last-child { width: 18%; background: var(--fg); }
.mpage__wf .f { height: 16px; box-shadow: inset 0 0 0 1px var(--divider); flex: none; }
.mpage__body { padding: 18px 20px 24px; display: flex; flex-direction: column; gap: 8px; }
.mpage__body .h3 { margin: 0; }
.mpage__body p { margin: 0; font-size: 14px; line-height: 22px; color: var(--muted); }
.js-in .msite, .js-in .mserp { opacity: 0; transform: translateY(18px); transition: opacity .7s ease, transform .7s cubic-bezier(.2,.7,.2,1); }
.js-in .mrdv { opacity: 0; transform: translate(-16px, 16px); transition: opacity .6s ease .45s, transform .6s cubic-bezier(.2,.7,.2,1) .45s; }
.js-in .mtoast { opacity: 0; transform: translateY(-10px); transition: opacity .5s ease 1.1s, transform .5s cubic-bezier(.2,.7,.2,1) 1.1s; }
.js-in .mserp__hit { transition: box-shadow .5s ease .6s; box-shadow: inset 0 0 0 1px transparent; }
.js-in .mserp__funnel b { transform-origin: left; transform: scaleX(0); transition: transform .8s cubic-bezier(.2,.7,.2,1) .8s; }
.js-in.is-in .msite, .js-in.is-in .mserp, .js-in.is-in .mrdv, .js-in.is-in .mtoast { opacity: 1; transform: none; }
.js-in.is-in .mserp__hit { box-shadow: inset 0 0 0 1px var(--fg); }
.js-in.is-in .mserp__funnel b { transform: none; }
.dark .mpage, .sec.dark .mpage { background: var(--card); color: var(--fg); }
.dark .mpage__wf, .sec.dark .mpage__wf { background: var(--bg); box-shadow: none; }
.dark .mpage__body .h3 { color: var(--fg); }
.dark .mpage__body p { color: var(--muted); }
.dark .sec__intro { color: var(--dark-muted); }
.dark .cband { background: transparent; box-shadow: inset 0 0 0 1px var(--dark-line); }
.dark .split-head .h2 { color: var(--dark-fg); }
@media (max-width: 1100px) { .mpages { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 900px) {
  .mstory__grid, .mrules { grid-template-columns: minmax(0, 1fr); }
  .mstory--rev .mstory__art { order: 0; }
  .mrules { gap: 32px; }
  .mstory__art { padding: 24px 0 56px; }
  .mrdv { left: 0; width: 190px; }
  .mtoast { right: 0; }
  .msite__hero { min-height: 200px; }
  .msite__txt strong { font-size: 17px; line-height: 21px; }
}
@media (max-width: 560px) {
  .mpages { grid-template-columns: minmax(0, 1fr); }
  .msite__hero { grid-template-columns: minmax(0, 1fr); }
  .msite__img { height: 120px; }
  .msite__links { display: none; }
}
@media (max-width: 900px) {
  .works--3 { grid-template-columns: 1fr; }
  .eco2--rev .eco2__img { order: 0; }
}
'''


def esc(t):
    return H.escape(t, quote=True)


def head_seo(live_head):
    """Balises SEO de la page en ligne."""
    import v2_prix
    import v2_metas
    live_head = v2_metas.fix(v2_prix.no_price(v2_prix.no_care(live_head)))
    keep = []
    for pat in (r'<title>.*?</title>',
                r'<meta name="description"[^>]*>',
                r'<link rel="canonical"[^>]*>',
                r'<link rel="alternate"[^>]*>',
                r'<meta property="og:[^"]*"[^>]*>',
                r'<meta name="twitter:[^"]*"[^>]*>',
                r'<script\b[^>]*type="application/ld\+json"[^>]*>.*?</script>'):
        keep += re.findall(pat, live_head, re.S)
    return '\n'.join(keep)


def strip_seo(home_head):
    for pat in (r'<title>.*?</title>\s*',
                r'<meta name="description"[^>]*>\s*',
                r'<link rel="canonical"[^>]*>\s*',
                r'<link rel="alternate"[^>]*>\s*',
                r'<meta property="og:[^"]*"[^>]*>\s*',
                r'<meta name="twitter:[^"]*"[^>]*>\s*',
                r'<script type="application/ld\+json">.*?</script>\s*'):
        home_head = re.sub(pat, '', home_head, flags=re.S)
    return home_head


def home_section(main, sid=None, cls=None):
    """Une section de l'accueil, repérée par son id ou sa classe."""
    if sid:
        i = main.index(f'id="{sid}"')
    else:
        i = main.index(f'<section class="{cls}"')
    a = main.rindex('<section', 0, i + 1) if sid else i
    b = main.index('</section>', a) + len('</section>')
    return main[a:b]


HERO_TEXTS = os.path.join(ROOT, 'lab', 'v2-hero.json')


def hero_texts():
    """Titres et textes du hero réécrits pour tenir en 2 lignes (lab/v2-hero.json)."""
    try:
        return json.load(open(HERO_TEXTS, encoding='utf-8'))
    except FileNotFoundError:
        return {}


def hero(d, home_main, slug=None, cta=None, clients=True):
    """Le hero de l'accueil (mains, badge, logos clients) avec le titre et le texte de la page."""
    o = hero_texts().get(slug or '', {})
    h1, lead = o.get('h1', d['h1']), o.get('lead', d.get('subtitle', ''))
    nb = lambda t: re.sub(r' ([:;?!])', '&nbsp;\\1', t)  # pas de « : » seul en début de ligne
    h1, lead = nb(h1), nb(lead)
    h = home_section(home_main, cls='hero')
    h = re.sub(r'<h1 class="h1">.*?</h1>', f'<h1 class="h1">{h1}</h1>', h, count=1, flags=re.S)
    h = re.sub(r'<p class="hero__lead t16">.*?</p>', f'<p class="hero__lead t16">{lead}</p>', h, count=1, flags=re.S)
    cta = cta or [('/lab/v2/tarifs/', 'Voir les tarifs'), ('#contact', 'Réserver un appel')]
    btns = (f'<a class="btn btn--light" href="{cta[0][0]}">{cta[0][1]}</a>\n'
            f'              <a class="btn btn--dark" href="{cta[1][0]}">{cta[1][1]}</a>')
    h = re.sub(r'<div class="hero__cta">.*?</div>', f'<div class="hero__cta">\n              {btns}\n            </div>',
               h, count=1, flags=re.S)
    if not clients:
        i = h.find('<div class="clients">')
        if i > -1:
            h = h[:i] + '</div>\n  </section>'
    return h


def stories(d):
    out = []
    for i, st in enumerate(d.get('story', [])):
        white = ' sec--white' if i % 2 == 0 else ''
        rev = ' eco2--rev' if i % 2 == 1 else ''
        paras = '\n'.join(f'<p class="eco2__lead">{p}</p>' for p in st.get('paragraphs', []))
        img = ''
        if st.get('img'):
            img = (f'<div class="eco2__img"><img src="{esc(st["img"])}" alt="{esc(st.get("alt", ""))}" '
                   f'width="{st.get("width", 1400)}" height="{st.get("height", 875)}" loading="lazy"></div>')
        out.append(f'''<section class="sec{white}">
    <div class="wrap eco2{rev}">
      {img}
      <div class="eco2__body">
        <h2 class="h2">{st["title"]}</h2>
        {paras}
      </div>
    </div>
  </section>''')
    return '\n\n  '.join(out)


CITIES = ('annecy', 'chambery', 'geneve', 'munich', 'strasbourg')
SECTION_TITLES = os.path.join(ROOT, 'lab', 'v2-sections.json')
# offres standard (sans ville), seulement en V2 ; les pages ville restent à part
GENERIC = os.path.join(ROOT, 'lab', 'v2-services-generiques.json')


def is_city(slug):
    return any(slug.endswith('-' + c) for c in CITIES)


def city_intro(d, slug):
    """Pages ville : les trois blocs du contenu en cartes, puis un bandeau de prise de rendez-vous."""
    try:
        titles = json.load(open(SECTION_TITLES, encoding='utf-8'))
    except FileNotFoundError:
        titles = {}
    cards = []
    for i, st in enumerate(d.get('story', []), 1):
        eb = f'<span>{esc(st["eyebrow"])}</span>' if st.get('eyebrow') else ''
        paras = ''.join(f'<p>{p}</p>' for p in st.get('paragraphs', []))
        cards.append(f'<article class="ccard"><div class="ccard__top"><span>{i:02d}</span>{eb}</div>'
                     f'<h3 class="h3">{st["title"]}</h3>{paras}</article>')
    h2 = titles.get(slug) or (d.get('story') or [{}])[0].get('title', '')
    return f'''<section class="sec cintro">
    <div class="wrap">
      <div class="split-head split-head--stack"><h2 class="h2">{h2}</h2></div>
      <div class="ccards">{''.join(cards)}</div>
      <div class="cband">
        <div><h3 class="h3">Parlons de votre projet.</h3><p>Un appel de 30 minutes en visio pour comprendre votre projet et vous donner un devis précis.</p></div>
        <div class="cband__btns"><a class="btn btn--light" href="#contact">Réserver un appel <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn--line" href="/lab/v2/tarifs/">Voir les tarifs</a></div>
      </div>
    </div>
  </section>'''


def city_focus(d):
    f = d.get('focus')
    if not f:
        return ''
    paras = '\n'.join(f'<p class="eco2__lead">{p}</p>' for p in f.get('paragraphs', []))
    links = ''.join(f'<a href="{esc(l["href"])}">{esc(l["label"])}<i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>'
                    for l in f.get('links', []))
    nav = f'<div class="cfocus__nav-label">{esc(f["nav_label"])}</div>' if f.get('nav_label') else ''
    side = f'<nav class="cfocus__links" aria-label="{esc(f.get("nav_label") or "Nos prestations")}">{nav}{links}</nav>' if links else ''
    return f'''<section class="sec sec--white">
    <div class="wrap cfocus">
      <div><h2 class="h2">{f["title"]}</h2>{paras}</div>
      {side}
    </div>
  </section>'''



def is_metier(slug):
    return slug.startswith('site-web-')


IN_VIEW_JS = """<script>
(function () {
  var els = document.querySelectorAll('.js-in');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    els.forEach(function (e) { e.classList.add('is-in'); }); return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0, rootMargin: '0px 0px -12% 0px' });
  els.forEach(function (e) { io.observe(e); });
})();
</script>"""


CTA_BAND = """<div class="cband">
        <div><h3 class="h3">Parlons de votre projet.</h3><p>Un appel de 30 minutes en visio pour comprendre votre projet et vous donner un devis précis.</p></div>
        <div class="cband__btns"><a class="btn btn--light" href="#contact">Réserver un appel <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn--line" href="/lab/v2/tarifs/">Voir les tarifs</a></div>
      </div>"""


def metier_site(st, pk):
    img = (f'<img src="{esc(st["img"])}" alt="" width="{st.get("width", 1400)}" height="{st.get("height", 875)}" loading="lazy">'
           if st.get('img') else '')
    slots = ''.join('<i class="on"></i>' if i == 4 else '<i></i>' for i in range(6))
    return f"""<div class="mstory__art js-in" aria-hidden="true">
        <div class="msite">
          <div class="msite__bar"><i></i><i></i><i></i><span>{pk.get('url', '')}</span></div>
          <div class="msite__nav"><b>{pk.get('brand', '')}</b><span class="msite__links"><i></i><i></i><i></i></span><span class="msite__cta">{pk.get('cta', '')}</span></div>
          <div class="msite__hero"><div class="msite__txt"><strong>{pk.get('hero', '')}</strong><p>{pk.get('after', '')}</p><span class="msite__btn">{pk.get('cta', '')}</span></div><div class="msite__img">{img}</div></div>
          <div class="msite__rows"><i></i><i></i><i></i></div>
        </div>
        <div class="mrdv"><b>{pk.get('rdv_head', '')}</b><div class="mrdv__slots">{slots}</div><span class="mrdv__btn">{pk.get('rdv_btn', '')}</span></div>
        <div class="mtoast"><i class="fa-solid fa-check"></i>{pk.get('toast', '')}</div>
      </div>"""


def metier_serp(pk):
    ghost = '<div class="mserp__ghost"><i></i><i></i><i></i></div>'
    letter = (pk.get('brand') or 'M')[:1]
    fun = pk.get('funnel') or []
    widths = [100, 64, 38, 22]
    funnel = ''.join(f'<div><em>{f}</em><span><b style="width:{widths[i] if i < len(widths) else 15}%"></b></span></div>' for i, f in enumerate(fun))
    funnel = f'<div class="mserp__funnel">{funnel}</div>' if funnel else ''
    return f"""<div class="mstory__art js-in" aria-hidden="true">
        <div class="mserp">
          <div class="mserp__q"><i class="fa-solid fa-magnifying-glass"></i>{pk.get('query', '')}</div>
          <div class="mserp__tabs"><span>Tous</span><span>Maps</span><span>Images</span><span>Actualités</span></div>
          {ghost}
          <div class="mserp__hit"><div class="mserp__site"><b>{letter}</b>{pk.get('url', '')}</div><span class="mserp__title">{pk.get('serp', '')}</span><p>{pk.get('after', '')}</p></div>
          {ghost}
          {funnel}
        </div>
      </div>"""


def metier_stories(d, slug=''):
    """Pages métier : chaque bloc de texte avec une illustration codée (site du métier, puis résultat Google)."""
    pk = d.get('package') or {}
    try:
        titles = json.load(open(SECTION_TITLES, encoding='utf-8'))
    except FileNotFoundError:
        titles = {}
    out = []
    stories_ = d.get('story', [])[:2]
    try:
        added = json.load(open(os.path.join(ROOT, 'lab', 'v2-groups.json'), encoding='utf-8')).get('add', {}).get(slug, [])
    except FileNotFoundError:
        added = []
    has_pages = any(g.get('id') == 'pages' for g in d.get('cards', []) + added)
    band = '' if has_pages else f'<div class="wrap">{CTA_BAND}</div>'
    for i, st in enumerate(stories_):
        paras = '\n'.join(f'<p class="eco2__lead">{p}</p>' for p in st.get('paragraphs', []))
        art = metier_site(st, pk) if i == 0 else metier_serp(pk)
        cls = 'sec mstory' if i == 0 else 'sec sec--white mstory mstory--rev'
        out.append(f"""<section class="{cls}">
    <div class="wrap mstory__grid">
      <div class="mstory__body"><h2 class="h2">{titles.get(f"{slug}#{i}") or st["title"]}</h2>
        {paras}
      </div>
      {art}
    </div>
    {band if i == len(stories_) - 1 else ''}
  </section>""")
    return '\n\n  '.join(out)





WIREFRAMES = [
    '<i class="t"></i><i class="w"></i><i></i><i class="s"></i><i class="b"></i>',
    '<div class="r"><span><em></em><i></i><i class="s"></i></span><span><em></em><i></i><i class="s"></i></span><span><em></em><i></i><i class="s"></i></span></div>',
    '<i class="t"></i><div class="row"><i></i><i></i></div><div class="row"><i></i><i></i></div><div class="row"><i></i><i></i></div>',
    '<i class="t"></i><div class="f"></div><div class="f"></div><div class="f"></div><i class="b"></i>',
]


def metier_groups(d, slug=''):
    """Pages métier : règles en colonnes numérotées, pages avec une maquette filaire ; les autres groupes au format habituel."""
    out = []
    groups = d.get('cards', [])
    try:
        cfg = json.load(open(os.path.join(ROOT, 'lab', 'v2-groups.json'), encoding='utf-8'))
    except FileNotFoundError:
        cfg = {}
    groups = (cfg.get('add', {}).get(slug, [])
              + [g for g in groups if g.get('id') not in cfg.get('remove', [])])
    for gi, g in enumerate(groups):
        cards = g.get('cards', [])
        intro = '\n'.join(f'<p class="t17 muted sec__intro">{p}</p>' for p in g.get('intro', []))
        outro = '\n'.join(f'<p class="sec__outro">{p}</p>' for p in g.get('outro', []))
        sid = f' id="{esc(g["id"])}"' if g.get('id') else ''
        has_link = any(c.get('href') for c in cards) or any(c.get('img') for c in cards)
        if g.get('id') == 'cadre' and not has_link:
            items = ''.join(f'<div class="mrule"><span class="mrule__n">{i:02d}</span><h3 class="h3">{c["title"]}</h3><p>{c.get("text", "")}</p></div>'
                            for i, c in enumerate(cards, 1))
            grid = f'<div class="mrules">{items}</div>'
            cls = 'sec sec--white'
        elif g.get('id') == 'pages' and not has_link:
            items = ''.join(f'<div class="mpage"><div class="mpage__wf" aria-hidden="true">{WIREFRAMES[i % 4]}</div>'
                            f'<div class="mpage__body"><h3 class="h3">{c["title"]}</h3><p>{c.get("text", "")}</p></div></div>'
                            for i, c in enumerate(cards))
            grid = f'<div class="mpages">{items}</div>'
            cls = 'sec dark'
        else:
            out.append(card_groups({'cards': [g]}))
            continue
        band = CTA_BAND if g.get('id') == 'pages' else ''
        out.append(f"""<section class="{cls}"{sid}>
    <div class="wrap">
      <div class="split-head split-head--stack">
        <h2 class="h2">{g["title"]}</h2>
        {intro}
      </div>
      {grid}
      {outro}
      {band}
    </div>
  </section>""")
    return '\n\n  '.join(out)

def card_groups(d):
    out = []
    for g in d.get('cards', []):
        intro = '\n'.join(f'<p class="t17 muted sec__intro">{p}</p>' for p in g.get('intro', []))
        # « À lire aussi » vers le blog retiré de la V2 (demande de Maxens, 2026-12-21)
        outro = '\n'.join(f'<p class="sec__outro">{p}</p>' for p in g.get('outro', []) if 'lire aussi' not in p.lower())
        cards = g.get('cards', [])
        if cards and all(c.get('img') for c in cards):
            items = []
            for c in cards:
                tgt = ' target="_blank" rel="noopener"' if c.get('external') else ''
                items.append(f'''<a class="work" href="{esc(c["href"])}"{tgt}>
          <div class="work__img"><img src="{esc(c["img"])}" alt="{esc(c.get("alt", ""))}" width="{c.get("img_w", 1450)}" height="{c.get("img_h", 1088)}" loading="lazy"></div>
          <div class="work__meta"><div class="work__info"><h3 class="h3">{c["title"]}</h3><p class="t14 muted" style="margin:0">{c.get("text", "")}</p></div><span class="square-btn" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span></div>
        </a>''')
            n = len(items)
            grid = f'<div class="works{" works--3" if n == 3 else ""}">' + '\n'.join(items) + '</div>'
        else:
            items = []
            for c in cards:
                num = f'<span class="scard__num">{esc(str(c["num"]))}</span>' if c.get('num') else ''
                inner = (f'{num}<h3 class="h3">{c["title"]}</h3><p class="t14 muted">{c.get("text", "")}</p>'
                         f'<span class="scard__foot"><span>{c.get("link") or "En savoir plus"}</span>'
                         f'<span class="square-btn" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span></span>')
                if c.get('href'):
                    tgt = ' target="_blank" rel="noopener"' if c.get('external') else ''
                    items.append(f'<a class="scard" href="{esc(c["href"])}"{tgt}>{inner}</a>')
                else:
                    items.append(f'<div class="scard">{inner}</div>')
            grid = f'<div class="scards{" scards--5" if len(items) == 5 else ""}">' + '\n'.join(items) + '</div>'
        sid = f' id="{esc(g["id"])}"' if g.get('id') else ''
        out.append(f'''<section class="sec"{sid}>
    <div class="wrap">
      <div class="split-head split-head--stack">
        <h2 class="h2">{g["title"]}</h2>
        {intro}
      </div>
      {grid}
      {outro}
    </div>
  </section>''')
    return '\n\n  '.join(out)


def faq(d):
    items = []
    for i, f in enumerate(d.get('faq', [])):
        a = f['a'] if f['a'].lstrip().startswith('<') else f'<p>{f["a"]}</p>'
        items.append(f'<details{" open" if i == 0 else ""}><summary>{f["q"]}</summary>{a}</details>')
    return f'''<section class="sec" id="faq">
    <div class="wrap">
      <h2 class="h2 faqk__title">FAQ</h2>
      <div class="faqk">
        {chr(10).join(items)}
      </div>
    </div>
  </section>'''


class Shell:
    """La coquille de l'accueil V2 : en-tête, menu, styles, scripts, sections communes."""

    def __init__(self, extra_css=''):
        home = open(HOME, encoding='utf-8').read()
        self.home = home
        self.h0, self.h1 = home.index('<head>') + len('<head>'), home.index('</head>')
        m0 = home.index('<main')
        self.m0e = home.index('>', m0) + 1
        self.m1 = home.index('</main>')
        self.main = home[self.m0e:self.m1]
        base_head = strip_seo(home[self.h0:self.h1])
        base_head = re.sub(r'<meta name="robots"[^>]*>\s*', '', base_head)
        self.base_head = base_head.replace('</style>', EXTRA_CSS + extra_css + '</style>', 1)

    def sec(self, sid=None, cls=None):
        return home_section(self.main, sid=sid, cls=cls)

    def write(self, slug, main, rewrite_links):
        live_path = os.path.join(ROOT, slug, 'index.html')
        if os.path.exists(live_path):
            live = open(live_path, encoding='utf-8').read()
            seo = head_seo(live[live.index('<head>'):live.index('</head>')])
        else:  # page qui n'existe qu'en V2 (offres standard) : titre et description de lab/v2-services-generiques.json
            g = json.load(open(GENERIC, encoding='utf-8')).get(slug, {})
            if not g and slug == 'devis':  # page qui n'existe qu'en V2
                import v2_devis
                g = {'title': v2_devis.TITLE, 'description': v2_devis.DESCRIPTION}
            seo = f'<title>{esc(g.get("title", slug))}</title>\n<meta name="description" content="{esc(g.get("description", ""))}">'
        head = '<head>\n<meta name="robots" content="noindex, nofollow">\n' + seo + '\n' + self.base_head
        home = self.home
        page = home[:home.index('<head>')] + head + home[self.h1:self.m0e] + '\n  ' + main + '\n' + home[self.m1:]
        page = rewrite_links(page, slug)
        dst = os.path.join(OUT, slug, 'index.html')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(page)


def build(pageset_map, rewrite_links, mono=None, pages=None):
    """Pages secteur (data/sectors.json) et pages d'offres (data/services.json) présentes dans `pages`."""
    sh = Shell()
    data = dict(json.load(open(os.path.join(ROOT, 'data', 'sectors.json'), encoding='utf-8')))
    services = json.load(open(os.path.join(ROOT, 'data', 'services.json'), encoding='utf-8'))
    for k, v in services.items():
        if pages is None or k in pages:
            data[k] = v
    generic = json.load(open(GENERIC, encoding='utf-8'))
    for k, v in generic.items():
        if pages is None or k in pages:
            data[k] = v
    common = [sh.sec(sid='chiffres'), sh.sec(sid='comparatif')]
    merz = sh.sec(cls='mq')
    tail = '\n\n  '.join(sh.sec(sid=s) for s in ('process', 'tarifs', 'avis'))
    contact = sh.sec(sid='contact')
    works = sh.sec(sid='realisations')
    n = 0
    for slug, d in data.items():
        if pages is not None and slug not in pages:
            continue
        has_imgs = any(c.get('img') for g in d.get('cards', []) for c in g.get('cards', []))
        if is_metier(slug):
            parts = [hero(d, sh.main, slug), metier_stories(d, slug), common[0], metier_groups(d, slug), IN_VIEW_JS]
        elif is_city(slug) or slug in generic:
            parts = [hero(d, sh.main, slug), city_intro(d, slug), common[0], city_focus(d), card_groups(d)]
        else:
            parts = [hero(d, sh.main, slug), stories(d), common[0], card_groups(d)]
        if not has_imgs:
            parts.append(works)
        parts += [film_section(), common[1], merz, tail, faq(d), contact]
        sh.write(slug, '\n\n  '.join(p for p in parts if p), rewrite_links)
        n += 1
    return n
