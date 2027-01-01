#!/usr/bin/env python3
"""Pages de la V2 sans fichier de contenu (tarifs, MSD Care, réalisations, blog, glossaire, outils, à propos),
reconstruites sur le modèle de l'accueil V2 (lab/home-v2) à partir du contenu des pages en ligne.

Appelé par lab/v2-build.py. Le contenu (titres, textes, listes, FAQ, cartes) est lu dans la page en ligne
et remis dans les composants de l'accueil : hero, cartes, formules, tableau, FAQ, sections communes
(chiffres, avis Merz, process, tarifs, avis, environnement, réservation).
Écrit lab/v2/<page>/index.html (pages de test en noindex).
"""
import glob
import html
import html as H
import json
import os
import re

from v2_film import film_section
import v2_devis
import v2_util
import v2_old
import v2_prix
import v2_metas
from v2_sectors import OUT, ROOT, Shell, esc, hero, hero_texts

EXTRA_CSS = '''
/* ---- autres pages (lab/v2_pages.py) ---- */
.plans--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.plans--3 .plan .rows .row { grid-template-columns: 1fr; }
.ctable-wrap { overflow-x: auto; margin-top: 8px; }
.ctable { width: 100%; border-collapse: collapse; font-size: 15px; line-height: 22px; min-width: 640px; }
.ctable th, .ctable td { text-align: left; padding: 18px 16px; border-bottom: 1px solid var(--divider); vertical-align: top; }
.ctable th { font-weight: 600; font-size: 14px; color: var(--muted); }
.ctable td:first-child { font-weight: 600; color: var(--fg); }
.ctable td { color: var(--muted); }
.ctable td.yes { color: var(--fg); }
.ctable--no { min-width: 0; } .ctable--no tr:first-child td { border-top: 1px solid var(--divider); }
@media (max-width: 720px) { .ctable--no td { display: block; padding: 0 0 16px; } .ctable--no td:first-child { padding: 16px 0 2px; border-bottom: 0; } .ctable--no tr:first-child td + td { border-top: 0; } }
.gloss { display: grid; grid-template-columns: 240px 1fr; border-top: 1px solid var(--divider); }
.gloss dt, .gloss dd { margin: 0; padding: 18px 0; border-bottom: 1px solid var(--divider); }
.gloss dt { font-weight: 600; padding-right: 24px; }
.gloss dd { color: var(--muted); font-size: 15px; line-height: 24px; }
.gloss__letter { grid-column: 1 / -1; font-size: 13px; color: var(--muted); padding: 28px 0 8px; border-bottom: 1px solid var(--divider); }
.hairs { list-style: none; margin: 20px 0 0; padding: 0; border-top: 1px solid var(--divider); }
.hairs li { padding: 12px 0; border-bottom: 1px solid var(--divider); font-size: 15px; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 16px; margin-top: 24px; }
.stats b { display: block; font-size: 32px; line-height: 36px; font-weight: 600; letter-spacing: -0.03em; }
.stats span { font-size: 14px; color: var(--muted); }
.works--blog { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.works--blog .work__img { aspect-ratio: 3 / 2; }
.works--blog .h3 { font-size: 17px; line-height: 24px; }
.work--off { display: none !important; }
/* ---- à propos V2 ---- */
.ahero { padding: 88px 0 48px; }
.ahero__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 40px 56px; align-items: start; }
.ahero__text { padding-top: 56px; }
.ahero .h1 { margin: 0; font-size: 56px; line-height: 60px; }
.ahero__lead { margin: 20px 0 0; max-width: 480px; font-size: 17px; line-height: 26px; color: var(--muted); }
.ahero__btns { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 32px; }
.atrust { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 0; margin-top: 36px; font-size: 14px; line-height: 20px; color: var(--fg); }
.atrust > * { display: inline-flex; align-items: center; gap: 10px; padding: 0 20px; border-left: 1px solid var(--divider); color: inherit; text-decoration: none; }
.atrust > :first-child { padding-left: 0; border-left: 0; }
.atrust a:hover { text-decoration: underline; text-underline-offset: 3px; }
.atrust__ft { height: 36px; width: auto; }
.atrust__dl { height: 20px; width: auto; }
.atrust__flag { width: 21px; height: 14px; box-shadow: 0 0 0 1px rgba(35,35,35,.14); }
@media (max-width: 600px) { .atrust { gap: 14px; } .atrust > * { padding: 0; border-left: 0; } }
.aeu { margin: 0; }
.aeu__map { position: relative; }
.aeu__map canvas { display: block; width: 100%; aspect-ratio: 1; }
@media (min-width: 901px) { .aeu { position: relative; z-index: 0; margin: -104px min(0px, calc((var(--wrap) - 100vw) / 2 + var(--gx))) -40px -96px; } .ahero__text { position: relative; z-index: 1; } }
.amap__pin { position: absolute; width: 14px; height: 14px; transform: translate(-50%, -50%); }
.amap__pin i { position: absolute; inset: 0; background: var(--card); border: 3px solid var(--fg); box-shadow: 0 0 0 5px rgba(35,35,35,.10); }
.amap__pin b { position: absolute; top: 50%; right: 24px; transform: translateY(-50%); padding: 4px 8px; background: var(--fg); color: var(--dark-fg); font-size: 12px; line-height: 16px; font-weight: 600; white-space: nowrap; }
.amap__pin--r b { right: auto; left: 24px; }
.amap__cap { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px 16px; margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--fg); font-size: 13px; line-height: 18px; color: var(--muted); }
.amap__key { display: inline-block; width: 8px; height: 8px; margin-right: 8px; background: var(--fg); vertical-align: 1px; }
.amani__text { margin: 0; max-width: 1080px; font-size: 44px; line-height: 52px; font-weight: 500; letter-spacing: -0.035em; color: var(--muted); }
.amani__text .accent { color: var(--fg); }
.amani__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 32px 72px; margin-top: 56px; padding-top: 32px; border-top: 1px solid var(--fg); }
.amani__grid p { margin: 0; font-size: 17px; line-height: 28px; color: var(--muted); }
.afacts { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 24px; }
.afacts li { display: flex; gap: 10px; align-items: baseline; padding: 12px 0; border-bottom: 1px solid var(--divider); font-size: 15px; line-height: 22px; }
.afacts li i { font-size: 11px; }
.afound { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr); gap: 40px 72px; align-items: center; }
.afound__art { margin: 0; }
.afound__img { aspect-ratio: 4 / 5; overflow: hidden; background: var(--dark-surface); }
.afound__img img { width: 100%; height: 100%; object-fit: cover; object-position: 54% 40%; display: block; }
.afound__cap { display: flex; justify-content: space-between; gap: 16px; margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--dark-line); font-size: 13px; line-height: 18px; color: var(--dark-muted); }
.afound__cap b { color: var(--dark-fg); font-weight: 600; }
.avals { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
.avcard { display: flex; flex-direction: column; padding: 24px; background: var(--card); color: var(--fg); }
.avcard--dark { background: var(--dark); color: var(--dark-fg); }
.avcard__art { margin: 0 0 20px; }
.avcard__art { padding: 0; }
.avcard__art canvas { display: block; width: 100%; height: auto; color: #232323; }
.avcard--dark .avcard__art canvas { color: var(--dark-fg); }
.avcard__n { font-size: 13px; line-height: 18px; color: var(--muted); }
.avcard.avcard--dark .avcard__n, .avcard.avcard--dark p { color: var(--dark-muted); }
.avcard .h3 { margin: 6px 0 8px; }
.avcard p { margin: 0; font-size: 15px; line-height: 23px; color: var(--muted); }
.afound__label { font-size: 13px; line-height: 18px; color: var(--dark-muted); margin-bottom: 16px; }
.afound .h2 { color: var(--dark-fg); margin: 0; }
.afound .h2 .accent { color: var(--dark-muted); }
.afound__text { margin: 24px 0 0; font-size: 16px; line-height: 26px; color: var(--dark-muted); }
.afound__text a { color: var(--dark-fg); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
.astats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: 36px; border-top: 1px solid var(--dark-line); }
.astats div { padding: 20px 20px 0 0; }
.astats div + div { padding-left: 20px; border-left: 1px solid var(--dark-line); }
.astats b { display: block; font-size: 40px; line-height: 44px; font-weight: 300; letter-spacing: -1.5px; color: var(--dark-fg); }
.astats span { display: block; margin-top: 6px; font-size: 13px; line-height: 18px; color: var(--dark-muted); }
.afound .btn { margin-top: 36px; }
@media (max-width: 900px) {
  .ahero { padding: 92px 0 40px; }
  .ahero__grid, .amani__grid, .afound, .afacts { grid-template-columns: minmax(0, 1fr); }
  .avals { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .amani__text { font-size: 28px; line-height: 35px; }
  .afound__art { max-width: 420px; }
  .astats { grid-template-columns: minmax(0, 1fr); }
  .astats div, .astats div + div { display: flex; align-items: baseline; gap: 16px; padding: 14px 0; border-left: 0; border-bottom: 1px solid var(--dark-line); }
  .astats b { flex: none; min-width: 96px; font-size: 30px; line-height: 34px; }
  .astats span { margin-top: 0; }
  .ahero .h1 { font-size: 30px; line-height: 34px; }
}
@media (max-width: 600px) { .avals { grid-template-columns: minmax(0, 1fr); } }
@media (min-width: 901px) and (max-width: 1100px) { .avals { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 901px) and (max-width: 1200px) { .ahero .h1 { font-size: 44px; line-height: 48px; } }
/* ---- outils V2 ---- */
.tgrid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-top: 40px; }
.ttile { background: var(--card); color: var(--fg); padding: 32px; min-height: 260px; display: flex; flex-direction: column; gap: 12px; }
.ttile__cat { font-size: 13px; line-height: 18px; color: var(--muted); }
.ttile__title { margin: 8px 0 0; font-size: 28px; line-height: 34px; font-weight: 600; letter-spacing: -0.03em; }
.ttile p { margin: 0; font-size: 15px; line-height: 24px; color: var(--muted); max-width: 420px; }
.ttile__foot { margin-top: auto; padding-top: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 14px; font-weight: 600; }
.ttile:hover .square-btn { background: #000; }
.ttile:hover .ttile__title { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 1px; }
@media (max-width: 900px) { .tgrid { grid-template-columns: minmax(0, 1fr); } .ttile { padding: 24px; min-height: 0; } .ttile__title { font-size: 22px; line-height: 28px; } }
/* ---- glossaire V2 ---- */
.gletters { display: flex; margin-top: 40px; box-shadow: inset 0 0 0 1px var(--divider); overflow-x: auto; scrollbar-width: none; }
.gletters::-webkit-scrollbar { display: none; }
.gletters a, .gletters span { flex: 1 0 34px; text-align: center; padding: 14px 0; border-right: 1px solid var(--divider); font-size: 14px; line-height: 18px; color: var(--fg); }
.gletters > :last-child { border-right: 0; }
.gletters span { color: var(--divider); }
.gletters a:hover { background: var(--fg); color: var(--bg); }
.gsearch { display: flex; align-items: center; gap: 12px; margin-top: 16px; padding: 0 18px; background: var(--card); box-shadow: inset 0 0 0 1px var(--divider); }
.gsearch i { color: var(--muted); font-size: 14px; }
.gsearch input { flex: 1; border: 0; outline: 0; background: transparent; padding: 16px 0; font: inherit; font-size: 15px; color: var(--fg); }
.gsearch:focus-within { box-shadow: inset 0 0 0 1px var(--fg); }
.ggroup { display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 32px; padding: 32px 0; border-top: 1px solid var(--fg); scroll-margin-top: 110px; }
.ggroup__l { font-size: 44px; line-height: 48px; font-weight: 300; letter-spacing: -1.5px; }
.gterm { display: grid; grid-template-columns: 260px minmax(0, 1fr); gap: 8px 32px; padding: 16px 0; border-bottom: 1px solid var(--divider); }
.gterm:first-child { padding-top: 6px; }
.gterm:last-child { border-bottom: 0; }
.gterm dt { font-weight: 600; font-size: 16px; line-height: 24px; }
.gterm dd { margin: 0; color: var(--muted); font-size: 15px; line-height: 24px; }
.gempty { display: none; padding: 32px 0; color: var(--muted); }
@media (max-width: 900px) {
  .ggroup { grid-template-columns: minmax(0, 1fr); gap: 8px; padding: 24px 0; }
  .ggroup__l { font-size: 32px; line-height: 36px; }
  .gterm { grid-template-columns: minmax(0, 1fr); gap: 4px; }
}
/* ---- blog V2 : journal ---- */
.bhero { padding: 104px 0 36px; }
.bhero__top { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 24px 64px; align-items: end; }
.bhero__kicker { font-size: 13px; line-height: 18px; color: var(--muted); margin-bottom: 16px; }
.bhero .h1 { margin: 0; }
.bhero__lead { margin: 16px 0 0; max-width: 560px; font-size: 17px; line-height: 26px; color: var(--muted); }
.bhero__count { text-align: right; font-size: 13px; line-height: 20px; color: var(--muted); }
.bhero__count b { display: block; font-size: 44px; line-height: 48px; font-weight: 300; letter-spacing: -1.5px; color: var(--fg); }
.btabs { display: flex; margin-top: 40px; box-shadow: inset 0 0 0 1px var(--divider); overflow-x: auto; scrollbar-width: none; }
.btabs::-webkit-scrollbar { display: none; }
.btab { flex: 1 0 auto; padding: 14px 20px; background: transparent; border: 0; border-right: 1px solid var(--divider); font: inherit; font-size: 14px; line-height: 18px; color: var(--muted); cursor: pointer; white-space: nowrap; }
.btab:last-child { border-right: 0; }
.btab span { margin-left: 6px; font-size: 12px; opacity: .7; }
.btab:hover { color: var(--fg); }
.btab.is-active { background: var(--fg); color: var(--bg); }
.bfeat { display: grid; grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr); background: var(--card); color: var(--fg); }
.bfeat__img { position: relative; aspect-ratio: 16 / 10; overflow: hidden; background: var(--bg); }
.bfeat__body { padding: 40px; display: flex; flex-direction: column; gap: 16px; }
.bfeat__label { font-size: 13px; line-height: 18px; color: var(--muted); }
.bfeat__title { margin: 0; font-size: 32px; line-height: 38px; font-weight: 600; letter-spacing: -0.03em; }
.bfeat__desc { margin: 0; font-size: 15px; line-height: 24px; color: var(--muted); }
.bfeat__foot { margin-top: auto; display: flex; justify-content: space-between; align-items: center; gap: 16px; font-size: 14px; font-weight: 600; }
.bimg img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: transform .6s cubic-bezier(.2,.7,.2,1); }
a:hover .bimg img, a:focus-visible .bimg img { transform: scale(1.03); }
.blist { margin-top: 48px; border-top: 1px solid var(--fg); }
.brow { display: grid; grid-template-columns: 150px minmax(0, 1fr) 160px 42px; gap: 32px; align-items: center; padding: 24px 0; border-bottom: 1px solid var(--divider); color: var(--fg); }
.brow__meta { font-size: 13px; line-height: 20px; color: var(--muted); }
.brow__meta b { display: block; font-weight: 600; color: var(--fg); }
.brow__title { margin: 0; font-size: 19px; line-height: 26px; font-weight: 600; letter-spacing: -0.02em; }
.brow__desc { margin: 6px 0 0; font-size: 14px; line-height: 22px; color: var(--muted); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.brow__img { position: relative; aspect-ratio: 3 / 2; overflow: hidden; background: var(--bg); }
.brow .square-btn { background: transparent; color: var(--fg); box-shadow: inset 0 0 0 1px var(--divider); }
.brow:hover .square-btn, .brow:focus-visible .square-btn, .bfeat:hover .square-btn { background: var(--fg); color: var(--bg); box-shadow: none; }
.brow:hover .brow__title { text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 1px; }
.brow--off, .brow--more, .brow--feat { display: none; }
.bmore { display: flex; justify-content: center; margin-top: 32px; }
.bempty { padding: 32px 0; color: var(--muted); display: none; }
@media (max-width: 900px) {
  .bhero { padding: 92px 0 28px; }
  .bhero__top { grid-template-columns: minmax(0, 1fr); }
  .bhero__count { text-align: left; }
  .bfeat { grid-template-columns: minmax(0, 1fr); }
  .bfeat__body { padding: 24px; }
  .bfeat__title { font-size: 24px; line-height: 30px; }
  .brow { grid-template-columns: minmax(0, 1fr) 96px; gap: 8px 16px; padding: 20px 0; }
  .brow__meta { grid-column: 1 / -1; display: flex; gap: 8px; }
  .brow__meta b::after { content: "·"; margin-left: 8px; font-weight: 400; color: var(--muted); }
  .brow .square-btn { display: none; }
  .brow__title { font-size: 16px; line-height: 22px; }
  .brow__desc { display: none; }
}
@media (max-width: 900px) {
  .plans--3, .works--blog { grid-template-columns: 1fr; }
  .gloss { grid-template-columns: 1fr; }
  .gloss dt { padding-bottom: 4px; border-bottom: 0; }
  .gloss dd { padding-top: 0; }
}
'''+v2_devis.CSS+v2_util.CSS

ARROW = '<span class="square-btn" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>'


# ------------------------------------------------------------------ lecture de la page en ligne
def live(slug):
    return open(os.path.join(ROOT, slug, 'index.html'), encoding='utf-8').read()


def text(s):
    """Texte brut d'un fragment HTML."""
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def inline(s):
    """Fragment HTML gardant seulement les liens, le gras et l'italique."""
    s = re.sub(r'<(?!/?(a|strong|b|em|i)\b)[^>]+>', '', s)
    s = re.sub(r'<i class="[^"]*"[^>]*>\s*</i>', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def block(page, cls=None, sid=None, start=None):
    """Le contenu d'une section de la page en ligne."""
    if start:
        i = page.index(start)
    elif sid:
        i = page.index(f'id="{sid}"')
    else:
        i = page.index(f'class="{cls}')
    a = page.rindex('<section', 0, i + 1) if not start else i
    b = page.index('</section>', a)
    return page[a:b]


def first(pat, s, default=''):
    m = re.search(pat, s, re.S)
    return m.group(1) if m else default


def hero_lead(page):
    h = block(page, cls='hero')
    return text(first(r'<p[^>]*>(.*?)</p>', h[h.index('</h1>'):] if '</h1>' in h else h))


def live_faq(page, cls='faq'):
    try:
        f = block(page, cls=cls)
    except ValueError:
        return []
    out = []
    for q, a in re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', f, re.S):
        a = re.sub(r'\s(data-i18n|class)="[^"]*"', '', a).strip()
        out.append({'q': text(q), 'a': a if a.startswith('<') else f'<p>{a}</p>'})
    return out


# ------------------------------------------------------------------ composants de l'accueil
def section(title, body, intro='', cls='sec', sid=None):
    i = f'\n        <p class="t17 muted sec__intro">{intro}</p>' if intro else ''
    sid = f' id="{sid}"' if sid else ''
    return f'''<section class="{cls}"{sid}>
    <div class="wrap">
      <div class="split-head split-head--stack">
        <h2 class="h2">{title}</h2>{i}
      </div>
      {body}
    </div>
  </section>'''


def scards(items):
    out = []
    for it in items:
        num = f'<span class="scard__num">{esc(it["num"])}</span>' if it.get('num') else ''
        foot = (f'<span class="scard__foot"><span>{it.get("link") or "En savoir plus"}</span>{ARROW}</span>'
                if it.get('href') else '')
        inner = f'{num}<h3 class="h3">{it["title"]}</h3><p class="t14 muted">{it.get("text", "")}</p>{foot}'
        if it.get('href'):
            out.append(f'<a class="scard" href="{esc(it["href"])}">{inner}</a>')
        else:
            out.append(f'<div class="scard">{inner}</div>')
    return '<div class="scards">' + '\n'.join(out) + '</div>'


def faq_section(items, title='FAQ'):
    if not items:
        return ''
    det = '\n        '.join(f'<details{" open" if i == 0 else ""}><summary>{f["q"]}</summary>{f["a"]}</details>'
                             for i, f in enumerate(items))
    return f'''<section class="sec" id="faq">
    <div class="wrap">
      <h2 class="h2 faqk__title">{title}</h2>
      <div class="faqk">
        {det}
      </div>
    </div>
  </section>'''


def story(title, paras, img=None, alt='', w=1400, h=875, rev=False, white=True, extra=''):
    p = '\n        '.join(f'<p class="eco2__lead">{x}</p>' for x in paras)
    im = (f'<div class="eco2__img"><img src="{esc(img)}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"></div>'
          if img else '')
    return f'''<section class="sec{" sec--white" if white else ""}">
    <div class="wrap eco2{" eco2--rev" if rev else ""}">
      {im}
      <div class="eco2__body">
        <h2 class="h2">{title}</h2>
        {p}{extra}
      </div>
    </div>
  </section>'''


def abs_img(src):
    src = src.replace('../', '/')
    return re.sub(r'^https://msd-media\.com', '', src)


# ------------------------------------------------------------------ pages
def p_tarifs(sh):
    page = v2_metas.fix(v2_prix.no_care(live('tarifs')))
    d = {'h1': text(first(r'<h1[^>]*>(.*?)</h1>', page)), 'subtitle': hero_lead(page)}
    # tableau comparatif
    t = page[page.index('pricing-compare-table'):]
    t = t[:t.index('</table>')]
    head = [text(x) for x in re.findall(r'<th[^>]*>(.*?)</th>', t, re.S)]
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', t[t.index('<tbody'):], re.S):
        cells = re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)
        tds = []
        for k, c in enumerate(cells):
            if 'fa-check' in c:
                tds.append('<td class="yes">✓</td>')
            else:
                tds.append(f'<td>{esc(text(c))}</td>')
        rows.append('<tr>' + ''.join(tds) + '</tr>')
    table = ('<div class="ctable-wrap"><table class="ctable"><thead><tr>' + ''.join(f'<th>{esc(x)}</th>' for x in head)
             + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')
    # ce qui n'est pas inclus : une carte par point
    c = page[page.index('id="non-inclus"'):]
    c = c[c.index('<ul'):c.index('</ul>')]
    cards = []
    for li in re.findall(r'<li[^>]*>(.*?)</li>', c, re.S):
        t, _, more = text(li).partition(': ')
        cards.append(f'<tr><td>{esc(t.strip())}</td><td class="muted">{esc(more[:1].upper() + more[1:])}</td></tr>')
    non_inclus = '<div class="ctable-wrap"><table class="ctable ctable--no"><tbody>' + ''.join(cards) + '</tbody></table></div>'
    parts = [hero(d, sh.main, 'tarifs', [('#comparer', 'Comparer les offres'), ('#contact', 'Réserver un appel')]),
             v2_prix.with_prices(sh.sec(sid='tarifs')),
             section('Comparez les offres en détail.', table, sid='comparer', cls='sec sec--white'),
             section("Ce qui n'est pas inclus.", non_inclus),
             sh.sec(sid='chiffres'), sh.sec(sid='realisations'), sh.sec(cls='mq'), sh.sec(sid='avis'),
             faq_section(live_faq(page)), sh.sec(sid='contact')]
    return parts


def p_care(sh):
    page = live('tarifs/msd-care')
    d = {'h1': text(first(r'<h1[^>]*>(.*?)</h1>', page)), 'subtitle': hero_lead(page)}
    ps = block(page, cls='pricing-section')
    plans, extras = [], []
    for c in re.split(r'<div class="pricing-card', ps)[1:]:
        title = text(first(r'pricing-card__title[^>]*>(.*?)</h3>', c))
        desc = text(first(r'pricing-card__desc[^>]*>(.*?)</p>', c))
        price = text(first(r'class="pricing-card__price"[^>]*>(.*?)</span>', c))
        per = text(first(r'pricing-card__price-from">(.*?)</span>', c))
        feats = [text(x) for x in re.findall(r'<li[^>]*>(.*?)</li>', c, re.S)]
        badge = text(first(r'pricing-card__badge[^>]*>(.*?)</span>', c))
        if price and len(plans) < 3:
            plans.append((title, desc, price, per, feats, badge))
        elif title:
            extras.append((title, desc, price, per, feats, badge))
    arts = []
    for i, (title, desc, price, per, feats, badge) in enumerate(plans):
        light = ' plan--light' if badge else ''
        tag = f'<span class="plan__tag mono">{esc(badge)}</span>' if badge else ''
        rows = ''.join(f'<div class="row">{esc(f)}</div>' for f in feats)
        btn = 'btn--dark' if badge else 'btn--line'
        arts.append(f'''<article class="plan{light}">{tag}
          <h3 class="plan__name h3">{esc(title)}</h3>
          <p class="plan__desc t17">{esc(desc)}</p>
          <p class="plan__price h1">{esc(price)}</p>
          <p class="plan__note t14">{esc(per)}</p>
          <div class="rows">{rows}</div>
          <a class="btn btn--sm {btn}" href="#contact">Choisir {esc(title)}</a>
        </article>''')
    ex = []
    for title, desc, price, per, feats, badge in extras:
        body = desc or ' · '.join(feats[:3])
        if price:
            body += f' {price} {per}.'
        ex.append(f'''<article class="extra">
          <span class="mono">{esc(badge or "En option")}</span>
          <h3 class="plan__name h3">{esc(title)}</h3>
          <p class="t17">{esc(body)}</p>
        </article>''')
    plans_sec = f'''<section class="sec dark" id="tarifs">
    <div class="wrap">
      <div class="plans-head"><h2 class="h2">Les formules MSD Care.</h2></div>
      <div class="plans plans--3">{"".join(arts)}</div>
      <div class="plans-extra">{"".join(ex)}</div>
      <p class="legal-note t13">Prix nets : TVA non applicable (article 293 B du CGI).</p>
    </div>
  </section>'''
    st = block(page, cls='story')
    items = []
    for k, (h3, rest) in enumerate(re.findall(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|$)', st, re.S)):
        items.append({'num': f'0{k + 1}', 'title': text(h3), 'text': text(first(r'<p[^>]*>(.*?)</p>', rest))})
    parts = [hero(d, sh.main, 'tarifs/msd-care', [('#tarifs', 'Voir les formules'), ('#contact', 'Réserver un appel')]),
             plans_sec,
             section(text(first(r'<h2[^>]*>(.*?)</h2>', st)) + '.', scards(items)),
             sh.sec(cls='mq'), sh.sec(sid='avis'), faq_section(live_faq(page)), sh.sec(sid='contact')]
    return parts


def p_realisations(sh):
    page = live('realisations')
    d = {'h1': text(first(r'<h1[^>]*>(.*?)</h1>', page)), 'subtitle': hero_lead(page)}
    w = sh.sec(sid='realisations')
    # tous les projets visibles sous « Toutes »
    w = w.replace('data-filter="featured">À la une', 'data-filter="featured">Toutes')
    w = re.sub(r'(<a class="work") (data-cat="[^"]*")( data-featured)?', r'\1 \2 data-featured', w)
    w = w.replace(' hidden>', '>')
    w = w.replace('<a class="work work--all"', '<a class="work work--all work--off"')
    w = w.replace('<h2 class="h2">Nos réalisations récentes</h2>', '<h2 class="h2">Toutes nos réalisations.</h2>')
    parts = [hero(d, sh.main, 'realisations', [('#realisations', 'Voir les projets'), ('#contact', 'Réserver un appel')]),
             w, sh.sec(sid='chiffres'), sh.sec(cls='mq'), sh.sec(sid='avis'), sh.sec(sid='environnement'),
             sh.sec(sid='contact')]
    return parts


def p_blog(sh):
    """Blog V2 : journal éditorial (article à la une, filtres par thème, liste en lignes)."""
    page = live('blog')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', page))
    lead = hero_lead(page)
    arts = []
    for href, body in re.findall(r'<a href="([^"]+)" class="blog-card"[^>]*>(.*?)</a>', page, re.S):
        slug = href.rstrip('/').split('/')[-1]
        desc = ''
        ap = os.path.join(ROOT, 'blog', 'articles', slug, 'index.html')
        if os.path.exists(ap):
            desc = H.unescape(first(r'<meta name="description" content="([^"]*)"', open(ap, encoding='utf-8').read()))
        arts.append({'href': href, 'img': abs_img(first(r'<img[^>]*src="([^"]+)"', body)),
                     'title': text(first(r'blog-card__title[^>]*>(.*?)</h3>', body)),
                     'tag': text(first(r'blog-card__tag[^>]*>(.*?)</span>', body)),
                     'date': text(first(r'<time[^>]*>(.*?)</time>', body)),
                     'dur': text(first(r'blog-card__duration[^>]*>(.*?)</span>', body)),
                     'desc': desc})
    tags = []
    for a_ in arts:
        if a_['tag'] and a_['tag'] not in tags:
            tags.append(a_['tag'])
    order = ['Site web', 'Landing page', 'SEO', 'IA', 'Local', 'Conversion']
    tags.sort(key=lambda t: order.index(t) if t in order else 99)
    tabs = (f'<button class="btab is-active" type="button" data-f="all">Tous<span>{len(arts)}</span></button>'
            + ''.join(f'<button class="btab" type="button" data-f="{esc(t)}">{esc(t)}<span>{sum(1 for x in arts if x["tag"] == t)}</span></button>'
                      for t in tags))
    f0 = arts[0]
    feat = f"""<a class="bfeat" href="{esc(f0['href'])}">
        <div class="bfeat__img bimg"><img src="{esc(f0['img'])}" alt="" width="1400" height="933"></div>
        <div class="bfeat__body"><span class="bfeat__label">À la une · {esc(f0['tag'])} · {esc(f0['date'])}</span>
          <h2 class="bfeat__title">{esc(f0['title'])}</h2><p class="bfeat__desc">{esc(f0['desc'])}</p>
          <span class="bfeat__foot"><span>Lire l'article · {esc(f0['dur'])}</span>{ARROW}</span></div>
      </a>"""
    rows = []
    for k, a_ in enumerate(arts):
        more = ' brow--feat' if k == 0 else (' brow--more' if k > 12 else '')
        rows.append(f"""<a class="brow{more}" href="{esc(a_['href'])}" data-tag="{esc(a_['tag'])}" data-dur="{esc(a_['dur'])}" data-date="{esc(a_['date'])}">
          <span class="brow__meta"><b>{esc(a_['tag'])}</b>{esc(a_['date'])}</span>
          <span><h3 class="brow__title">{esc(a_['title'])}</h3><p class="brow__desc">{esc(a_['desc'])}</p></span>
          <span class="brow__img bimg"><img src="{esc(a_['img'])}" alt="" width="1400" height="933" loading="lazy"></span>
          {ARROW}
        </a>""")
    js = """<script>
(function () {
  var tabs = document.querySelectorAll('.btab'), rows = [].slice.call(document.querySelectorAll('.brow')),
      feat = document.querySelector('.bfeat'), more = document.querySelector('.bmore'), empty = document.querySelector('.bempty');
  var showAll = false, cur = 'all';
  /* article à la une : un des 12 plus récents, différent à chaque visite */
  var k = Math.floor(Math.random() * Math.min(12, rows.length)), r = rows[k];
  if (k > 0) {
    rows.forEach(function (x) { x.classList.remove('brow--feat'); });
    r.classList.add('brow--feat');
    feat.href = r.getAttribute('href'); feat.dataset.tag = r.dataset.tag;
    feat.querySelector('img').src = r.querySelector('img').src;
    feat.querySelector('.bfeat__title').textContent = r.querySelector('.brow__title').textContent;
    feat.querySelector('.bfeat__desc').textContent = r.querySelector('.brow__desc').textContent;
    feat.querySelector('.bfeat__label').textContent = 'À la une · ' + r.dataset.tag + ' · ' + r.dataset.date;
    feat.querySelector('.bfeat__foot span').textContent = "Lire l'article · " + r.dataset.dur;
  }
  function apply() {
    var n = 0, featOn = cur === 'all' || feat.dataset.tag === cur;
    feat.style.display = featOn ? '' : 'none';
    rows.forEach(function (x) {
      var isFeat = x.classList.contains('brow--feat') || x.dataset.featHidden === '1';
      var ok = (cur === 'all' || x.dataset.tag === cur) && !(isFeat && featOn);
      if (x.classList.contains('brow--feat') && !featOn) { x.dataset.featHidden = '1'; x.classList.remove('brow--feat'); }
      if (x.dataset.featHidden === '1' && featOn) { x.classList.add('brow--feat'); delete x.dataset.featHidden; }
      x.classList.toggle('brow--off', !ok);
      if (ok) { n++; x.classList.toggle('brow--more', cur === 'all' && !showAll && n > 12); } else x.classList.remove('brow--more');
    });
    more.style.display = (cur === 'all' && !showAll && n > 12) ? '' : 'none';
    empty.style.display = (n || featOn) ? 'none' : 'block';
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () {
    tabs.forEach(function (x) { x.classList.toggle('is-active', x === t); x.setAttribute('aria-pressed', x === t); });
    cur = t.dataset.f; apply();
  }); });
  more.querySelector('button').addEventListener('click', function () { showAll = true; apply(); });
  apply();
})();
</script>"""
    feat = feat.replace('<a class="bfeat"', f'<a class="bfeat" data-tag="{esc(f0["tag"])}"', 1)
    hero_ = f"""<section class="bhero">
    <div class="wrap">
      <div class="bhero__top">
        <div><div class="bhero__kicker">Le blog MSD Media</div><h1 class="h1">{esc(h1)}</h1><p class="bhero__lead">{lead}</p></div>
        <div class="bhero__count"><b>{len(arts)}</b>articles, du plus récent au plus ancien</div>
      </div>
      <div class="btabs" role="toolbar" aria-label="Filtrer les articles par thème">{tabs}</div>
    </div>
  </section>"""
    body = f"""<section class="sec" id="articles" style="padding-top: 0">
    <div class="wrap">
      {feat}
      <div class="blist">{''.join(rows)}</div>
      <p class="bempty">Aucun article dans ce thème pour le moment.</p>
      <div class="bmore"><button class="btn btn--outline" type="button">Afficher les {len(arts) - 13} autres articles</button></div>
    </div>
  </section>"""
    return [hero_, body, sh.sec(sid='contact'), js]


def p_glossaire(sh):
    """Glossaire V2 : hero court, barre de lettres, recherche, termes groupés par lettre."""
    page = live('glossaire')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', page))
    rows = [(text(t), text(d_)) for t, d_ in re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', page, re.S)]
    groups = {}
    for t, d_ in rows:
        groups.setdefault(t[0].upper(), []).append((t, d_))
    letters = ''.join(f'<a href="#lettre-{l}">{l}</a>' if l in groups else f'<span aria-hidden="true">{l}</span>'
                      for l in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    body = ''.join(
        f'<div class="ggroup" id="lettre-{l}"><div class="ggroup__l">{l}</div><dl>'
        + ''.join(f'<div class="gterm"><dt>{esc(t)}</dt><dd>{esc(d_)}</dd></div>' for t, d_ in items)
        + '</dl></div>' for l, items in groups.items())
    hero_ = f"""<section class="bhero">
    <div class="wrap">
      <div class="bhero__top">
        <div><div class="bhero__kicker">Ressources MSD Media</div><h1 class="h1">{esc(h1)}</h1><p class="bhero__lead">Les mots du web, du SEO et de la conversion, expliqués simplement.</p></div>
        <div class="bhero__count"><b>{len(rows)}</b>termes, de A à Z</div>
      </div>
      <nav class="gletters" aria-label="Aller à une lettre">{letters}</nav>
      <label class="gsearch"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i><input type="search" placeholder="Chercher un terme, par exemple SEO local" aria-label="Chercher un terme"></label>
    </div>
  </section>"""
    sec = f"""<section class="sec" id="termes" style="padding-top: 16px">
    <div class="wrap">{body}<p class="gempty">Aucun terme ne correspond à cette recherche.</p></div>
  </section>"""
    js = """<script>
(function () {
  var inp = document.querySelector('.gsearch input'), groups = document.querySelectorAll('.ggroup'), empty = document.querySelector('.gempty');
  function norm(t) { return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }
  inp.addEventListener('input', function () {
    var q = norm(inp.value.trim()), total = 0;
    groups.forEach(function (g) {
      var n = 0;
      g.querySelectorAll('.gterm').forEach(function (t) { var ok = !q || norm(t.textContent).indexOf(q) > -1; t.style.display = ok ? '' : 'none'; if (ok) n++; });
      g.style.display = n ? '' : 'none'; total += n;
    });
    empty.style.display = total ? 'none' : 'block';
  });
})();
</script>"""
    return [hero_, sec, sh.sec(sid='contact'), js]


def p_outils(sh):
    """Outils V2 : hero court et les 4 outils en grandes cartes qui mènent à chaque outil."""
    page = live('outils')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', page))
    tt = block(page, cls='tool-tiles')
    tiles = []
    for a in re.split(r'<article class="tool-tile', tt)[1:]:
        href = first(r'<a class="hero__btn[^"]*" href="([^"]+)"', a)
        tiles.append(f"""<a class="ttile" href="{esc(href)}">
          <span class="ttile__cat">{esc(text(first(r'tools-directory__category[^>]*>(.*?)</p>', a)))}</span>
          <h2 class="ttile__title">{esc(text(first(r'<h3[^>]*>(.*?)</h3>', a)))}</h2>
          <p>{esc(text(first(r'tool-tile__lead[^>]*>(.*?)</p>', a)))}</p>
          <span class="ttile__foot"><span>{esc(text(first(r'<a class="hero__btn[^"]*"[^>]*>(.*?)</a>', a)))}</span>{ARROW}</span>
        </a>""")
    hero_ = f"""<section class="bhero">
    <div class="wrap">
      <div class="bhero__top">
        <div><div class="bhero__kicker">Ressources MSD Media</div><h1 class="h1">{esc(h1)}</h1><p class="bhero__lead">{hero_lead(page)}</p></div>
        <div class="bhero__count"><b>{len(tiles)}</b>outils gratuits, sans inscription</div>
      </div>
      <div class="tgrid" id="outils-liste">{''.join(tiles)}</div>
    </div>
  </section>"""
    return [hero_, faq_section(live_faq(page), 'Questions fréquentes sur les outils'), sh.sec(sid='contact')]


def p_apropos(sh):
    """À propos V2 : « msd. » géant en trame de points, manifeste, fondateur (portrait en points), valeurs en cartes alternées."""
    page = live('a-propos')
    ov = hero_texts().get('a-propos', {})
    h1 = ov.get('h1') or text(first(r'<h1[^>]*>(.*?)</h1>', page))
    lead = ov.get('lead') or hero_lead(page)
    AJ = lambda n: json.load(open(os.path.join(ROOT, 'lab', 'v2-art', f'apropos-{n}.json'), encoding='utf-8'))
    vals, eu = AJ('values'), AJ('europe')
    datas = [f'<script type="application/json" id="eu-data">{json.dumps(eu)}</script>']
    def grid(key, data, label, extra=''):
        if key != 'map':
            datas.append(f'<script type="application/json" id="lv-{key}">{json.dumps(data)}</script>')
        return (f'<canvas data-lv="lv-{key}" {extra} width="{data["nx"]}" height="{data["ny"]}" '
                f'style="aspect-ratio:{data["nx"]}/{data["ny"]}" role="img" aria-label="{esc(label)}"></canvas>')
    hero_ = f"""<section class="ahero">
    <div class="wrap ahero__grid">
      <div class="ahero__text">
        <div class="bhero__kicker">À propos</div>
        <h1 class="h1">{esc(h1)}</h1>
        <p class="ahero__lead">{lead}</p>
        <div class="ahero__btns"><a class="btn btn--dark" href="#contact">Réserver un appel <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn--outline" href="#fondateur">Le fondateur</a></div>
        <div class="atrust">
          <a href="https://lafrenchtechalpes.fr/annuaire/01a15924-cfef-7b8f-934e-6788da8a897b" target="_blank" rel="noopener"><img class="atrust__ft" src="/assets/img/logos/french-tech-full.webp" width="146" height="220" alt="French Tech Alpes">Membre French Tech</a>
          <a href="https://www.ledauphine.com/economie/2026/06/04/msd-media-l-agence-web-qui-veut-transformer-les-visiteurs-en-clients" target="_blank" rel="noopener">Vu dans <img class="atrust__dl" src="/assets/img/logos/le-dauphine-libere.svg" width="600" height="106" alt="Le Dauphiné Libéré"></a>
          <span><svg class="atrust__flag" viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#002654"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ce1126"/></svg>Basé en France</span>
        </div>
      </div>
      <figure class="aeu">
        <div class="aeu__map"><canvas data-eu role="img" aria-label="Carte de l'Europe en points : MSD Media à Annecy, son fondateur à Munich, des clients en France"></canvas>
          <span class="amap__pin" style="left:{eu['pins']['annecy'][0]}%;top:{eu['pins']['annecy'][1]}%"><i></i><b>Annecy</b></span>
          <span class="amap__pin amap__pin--r" style="left:{eu['pins']['munich'][0]}%;top:{eu['pins']['munich'][1]}%"><i></i><b>Munich</b></span></div>
      </figure>
    </div>
  </section>"""
    be = block(page, cls='belief')
    facts = ''.join(f'<li><i class="fa-solid fa-check" aria-hidden="true"></i>{esc(text(x))}</li>' for x in re.findall(r'<li[^>]*>(.*?)</li>', be, re.S))
    manifest = re.sub(r'\s+', ' ', first(r'<h2[^>]*>(.*?)</h2>', be)).strip()
    mani = f"""<section class="sec sec--white" id="histoire">
    <div class="wrap">
      <h2 class="amani__text">{manifest}</h2>
      <div class="amani__grid"><p>{inline(first(r'<p class="sub">(.*?)</p>', be))}</p><ul class="afacts">{facts}</ul></div>
    </div>
  </section>"""
    fo = block(page, sid='fondateur')
    stats = ''.join(f'<div><b>{text(b)}</b><span>{esc(text(sp))}</span></div>'
                    for b, sp in re.findall(r'<div class="eco__stat"><b>(.*?)</b><span>(.*?)</span></div>', fo, re.S))
    h2 = re.sub(r'\s+', ' ', first(r'<h2[^>]*>(.*?)</h2>', fo)).strip()
    found = f"""<section class="sec dark" id="fondateur">
    <div class="wrap afound">
      <figure class="afound__art"><div class="afound__img"><img src="/assets/img/maxens-soldan-fondateur-ceo-msd-media-annecy.webp" alt="Maxens Soldan, fondateur de MSD Media" width="1080" height="607" loading="lazy"></div>
        <figcaption class="afound__cap"><span><b>Maxens Soldan</b>, fondateur</span><span>Annecy, depuis juin 2025</span></figcaption></figure>
      <div>
        <div class="afound__label">Le fondateur</div>
        <h2 class="h2">{h2}</h2>
        <p class="afound__text">{inline(first(r'<p class="sub">(.*?)</p>', fo))}</p>
        <div class="astats">{stats}</div>
        <a class="btn btn--light" href="#contact">Réserver un appel avec Maxens <i class="fa-solid fa-arrow-right"></i></a>
      </div>
    </div>
  </section>"""
    pk = block(page, cls='package')
    VLABEL = {'satisfaction': "Une étoile, dessinée en points", 'reactivite': "Un éclair, dessiné en points",
              'surmesure': "Une paire de ciseaux, dessinée en points", 'rapidite': "Un chronomètre, dessiné en points"}
    def vimg(key):
        v = vals[key]
        datas.append(f'<script type="application/json" id="vd-{key}">{json.dumps({"nx": v["nx"], "ny": v["ny"], "bits": v["bits"]})}</script>')
        return (f'<canvas data-vd="vd-{key}" style="aspect-ratio:{v["nx"]}/{v["ny"]}" role="img" aria-label="{esc(VLABEL[key])}"></canvas>')
    order = ['satisfaction', 'reactivite', 'surmesure', 'rapidite']
    cards = []
    for k, (h, p_) in enumerate(re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>', pk, re.S)):
        name = order[k % 4]
        cards.append(f'<article class="avcard{" avcard--dark" if k % 2 else ""}"><div class="avcard__art">{vimg(name)}</div>'
                     f'<span class="avcard__n">0{k + 1}</span><h3 class="h3">{text(h)}</h3><p>{text(p_)}</p></article>')
    values = f"""<section class="sec">
    <div class="wrap">
      <div class="split-head split-head--stack"><h2 class="h2">{text(first(r'<h2[^>]*>(.*?)</h2>', pk))}</h2>
        <p class="t17 muted sec__intro">{text(first(r'<p class="sub">(.*?)</p>', pk))}</p></div>
      <div class="avals">{''.join(cards)}</div>
    </div>
  </section>"""
    js = "\n".join(datas) + """
<script>
(function () {
  var cv = document.querySelector('canvas[data-eu]'); if (!cv) return;   // même rendu que les mains de l'accueil
  var d = JSON.parse(document.getElementById('eu-data').textContent), NX = d.nx, NY = d.ny, raw = atob(d.bits);
  var on = []; for (var k = 0; k < NX * NY; k++) if ((raw.charCodeAt(k >> 3) >> (7 - (k & 7))) & 1) on.push([k % NX, (k / NX) | 0, Math.random()]);
  var ctx = cv.getContext('2d'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, T = 0, prev = 0, W, H, cell;
  function size() { var r = cv.getBoundingClientRect(), dp = window.devicePixelRatio || 1; W = r.width; H = r.height; cv.width = W * dp; cv.height = H * dp; ctx.setTransform(dp, 0, 0, dp, 0, 0); cell = W / NX; }
  function draw() {
    var p = reduce ? 9 : T / 1.6, g = Math.max(1, cell * .8);
    ctx.clearRect(0, 0, W, H); ctx.fillStyle = '#232323';
    for (var i = 0; i < on.length; i++) {
      var o = on[i], edge = 1 - Math.abs(o[0] / NX - .5) * 2;
      if (edge * .75 + o[2] * .25 > p) continue;
      ctx.fillRect(o[0] * cell, o[1] * cell, g, g);
    }
  }
  var last = 0;
  function loop(now) {
    if (!prev) prev = now; T += Math.min(now - prev, 50) / 1000; prev = now;
    if (now - last > 40) { draw(); last = now; }
    if (T / 1.6 < 1.02) requestAnimationFrame(loop); else draw();   /* fini : la carte reste fixe */
  }
  size(); if (reduce) draw(); else requestAnimationFrame(loop);
  addEventListener('resize', function () { size(); draw(); });
})();
</script>
<script>
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* images des valeurs : même rendu que les mains de l'accueil (points à 80 % de la cellule, apparition depuis les bords, puis fixes) */
  document.querySelectorAll('canvas[data-vd]').forEach(function (cv) {
    var d = JSON.parse(document.getElementById(cv.getAttribute('data-vd')).textContent), NX = d.nx, NY = d.ny, raw = atob(d.bits);
    var on = []; for (var k = 0; k < NX * NY; k++) if ((raw.charCodeAt(k >> 3) >> (7 - (k & 7))) & 1) on.push([k % NX, (k / NX) | 0, Math.random()]);
    var ctx = cv.getContext('2d'), T = reduce ? 9 : 0, prev = 0, W, H, cell, col;
    function size() { var r = cv.getBoundingClientRect(), dp = window.devicePixelRatio || 1; W = r.width; H = r.height; cv.width = W * dp; cv.height = H * dp; ctx.setTransform(dp, 0, 0, dp, 0, 0); cell = W / NX; col = getComputedStyle(cv).color; }
    function draw() {
      var p = reduce ? 9 : T / 1.6, g = Math.max(1, cell * .8);
      ctx.clearRect(0, 0, W, H); ctx.fillStyle = col;
      for (var i = 0; i < on.length; i++) { var o = on[i], edge = 1 - Math.abs(o[0] / NX - .5) * 2; if (edge * .75 + o[2] * .25 > p) continue; ctx.fillRect(o[0] * cell, o[1] * cell, g, g); }
    }
    function loop(now) { if (!prev) prev = now; T += Math.min(now - prev, 50) / 1000; prev = now; draw(); if (T / 1.6 < 1.02) requestAnimationFrame(loop); }
    size(); draw();
    addEventListener('resize', function () { size(); draw(); });
    if (reduce) return;
    var io = new IntersectionObserver(function (es) { if (!es[0].isIntersecting) return; io.disconnect(); requestAnimationFrame(loop); }, { threshold: .2 });
    io.observe(cv);
  });
  document.querySelectorAll('canvas[data-lv]').forEach(function (cv) {
    var d = JSON.parse(document.getElementById(cv.getAttribute('data-lv')).textContent), NX = d.nx, NY = d.ny;
    var cells = [], isMap = cv.hasAttribute('data-map'), ox = 0, oy = 0;
    if (isMap) { ox = d.cities.annecy[0] / 100 * NX; oy = d.cities.annecy[1] / 100 * NY; }
    for (var y = 0; y < NY; y++) for (var x = 0; x < NX; x++) {
      var v = +d.rows[y][x]; if (!v) continue;
      var o = isMap ? Math.hypot(x - ox, y - oy) / Math.hypot(NX, NY) : (NY - y) / NY;
      cells.push([x, y, v, o]);
    }
    var ctx = cv.getContext('2d'), C = 1, t = reduce ? 1 : 0;
    function fit() {
      var w = Math.round(cv.getBoundingClientRect().width * (window.devicePixelRatio || 1)) || NX * 4;
      C = Math.max(1, Math.round(w / NX)); cv.width = NX * C; cv.height = NY * C;   // pas entier : aucune ligne de moiré
    }
    function draw() {
      var st = getComputedStyle(cv), fg = st.color, lo = st.getPropertyValue('--lv-lo') || '#bdbdbd';
      ctx.clearRect(0, 0, cv.width, cv.height);
      var big = Math.max(1, Math.round(C * (isMap ? .62 : .84))), sm = Math.max(1, Math.round(C * (isMap ? .3 : .34)));
      for (var k = 0; k < cells.length; k++) {
        var c = cells[k];
        if (t < 1 && c[3] * .8 + ((k * 7919) % 97) / 97 * .2 > t) continue;
        var s = c[2] === 2 ? big : sm, off = Math.round((C - s) / 2);
        ctx.fillStyle = c[2] === 2 ? fg : lo;
        ctx.fillRect(Math.round(c[0] * C) + off, Math.round(c[1] * C) + off, s, s);
      }
    }
    fit(); draw();
    var rz; addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { fit(); draw(); }, 120); });
    if (reduce) { cv.parentNode.classList.add('is-in'); return; }
    var io = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; io.disconnect();
      var t0 = null;
      requestAnimationFrame(function step(ts) { if (t0 === null) t0 = ts; t = Math.min(1, (ts - t0) / (isMap ? 1600 : 900)); draw();
        if (t < 1) requestAnimationFrame(step); else cv.parentNode.classList.add('is-in'); });
    }, { threshold: .15 });
    io.observe(cv);
  });
})();
</script>"""
    return [hero_, mani, found, film_section(), sh.sec(sid='chiffres'), values, sh.sec(cls='mq'), sh.sec(sid='avis'),
            faq_section(live_faq(page), 'Questions fréquentes sur MSD Media'), sh.sec(sid='contact'), js]

PAGES = {
    'tarifs': p_tarifs, 'realisations': p_realisations, 'blog': p_blog,
    'glossaire': p_glossaire, 'outils': p_outils, 'a-propos': p_apropos, 'devis': lambda sh: v2_devis.page(),
    **v2_util.PAGES, **v2_old.PAGES,
}


# trame du hero propre à une page, à la place des mains (même format : NX,NY,base64 sur 1 bit)
HERO_ART = {}  # par défaut : les mains de l'accueil ; 'sites' = bande de fenêtres, None = rien, sinon chemin d'un .b64 dans lab/
SITES = [('ultherapy', 'Ultherapy Prime, Merz Aesthetics'), ('nation', 'Nation Startup'), ('belotero', 'BELOTERO, Merz Aesthetics'),
         ('agence-3xl', 'Agence 3XL'), ('radiesse', 'RADIESSE, Merz Aesthetics'), ('marie-troccaz', 'Marie Troccaz'),
         ('laurence', 'Laurence Daien Maestripieri'), ('maxime-sciare', 'Maxime Sciare'), ('celeritup', 'Céléritup')]
SITES_CSS = """<style>
.hero__sites { width: 100vw; margin-left: calc(50% - 50vw); display: flex; justify-content: center; gap: 16px; overflow: hidden; padding: 8px 0 4px; }
.hero__site { flex: none; width: 300px; margin: 0; background: #fff; border: 1px solid var(--divider); }
.hero__site:nth-child(even) { margin-top: 24px; }
.hero__site i { display: flex; gap: 5px; height: 20px; align-items: center; padding: 0 9px; border-bottom: 1px solid var(--divider); }
.hero__site i::before, .hero__site i::after, .hero__site b { content: ""; width: 6px; height: 6px; background: #d4d4d4; display: block; }
.hero__site img { display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; object-position: top center; }
@media (max-width: 767px) { .hero__sites { gap: 10px; } .hero__site { width: 200px; } .hero__site:nth-child(even) { margin-top: 14px; } }
</style>"""


def sites_strip():
    frames = ''.join(f'<figure class="hero__site"><i><b></b></i><img src="/lab/v2-art/sites/{f}.webp" alt="{esc(alt)}" width="800" height="500"></figure>'
                     for f, alt in SITES)
    return f'<div class="hero__sites">{frames}</div>'



# Illustration du hero propre à chaque page ville (même trame de points que les mains, même place).
# Sources : photochroms vers 1895 et cartes anciennes du domaine public (Wikimedia Commons).
PAGE_ART = {
    # Annecy : port et château d'Annecy, photochrom vers 1895 (domaine public)
    'seo-local-annecy': 'annecy-chateau', 'creation-site-web-annecy': 'annecy-chateau',
    'refonte-site-web-annecy': 'annecy-chateau', 'audit-seo-annecy': 'annecy-chateau',
    'agence-web-annecy': 'annecy-chateau', 'landing-page-annecy': 'annecy-chateau',
    # Chambéry : château des ducs de Savoie, photochrom vers 1895
    'agence-web-chambery': 'chambery-chateau',
    # Genève : la rade et le Mont-Blanc, carte postale ancienne
    'agence-web-geneve': 'geneve-rade',
    # Munich : Marienplatz, photochrom vers 1895
    'agence-web-munich': 'munich-marienplatz',
    # Strasbourg : la Petite France et la flèche de la cathédrale, eau-forte ancienne
    'agence-web-strasbourg': 'strasbourg-pf', 'creation-site-web-strasbourg': 'strasbourg-pf',
    'refonte-site-web-strasbourg': 'strasbourg-pf', 'seo-local-strasbourg': 'strasbourg-pf',
    'audit-seo-strasbourg': 'strasbourg-pf', 'landing-page-strasbourg': 'strasbourg-pf',
    # les pages métier gardent les mains de l'accueil
}

def apply_page_art():
    n_done = 0
    for slug, name in PAGE_ART.items():
        dst = os.path.join(OUT, slug, 'index.html')
        if not os.path.exists(dst):
            continue
        art = open(os.path.join(ROOT, 'lab', 'v2-art', 'metiers', name + '.b64')).read().strip()
        html = open(dst, encoding='utf-8').read()
        html, n = re.subn(r'(<script type="text/plain" id="hands-data">).*?(</script>)',
                          lambda m: m.group(1) + art + m.group(2), html, count=1, flags=re.S)
        assert n == 1, slug
        nx, ny = art.split(',')[:2]
        if ny != '162':  # image plus haute que les mains : elle descend dans l'espace au-dessus du texte, qui ne bouge pas
            extra = int(ny) - 162
            html, n = re.subn(r'<div class="hero__art" aria-hidden="true">',
                              f'<div class="hero__art" aria-hidden="true" style="aspect-ratio: {nx} / {ny}; margin-bottom: calc(-100vw * {extra} / {nx})">', html, count=1)
            assert n == 1, slug
        open(dst, 'w', encoding='utf-8').write(html); n_done += 1
    return n_done

def build(rewrite_links):
    sh = Shell(EXTRA_CSS)
    for slug, fn in PAGES.items():
        parts = fn(sh)
        sh.write(slug, '\n\n  '.join(p for p in parts if p), rewrite_links)
        if slug in v2_old.PAGES:
            v2_old.finish(slug, os.path.join(OUT, slug, 'index.html'))
        if slug in HERO_ART:
            dst = os.path.join(OUT, slug, 'index.html')
            html = open(dst, encoding='utf-8').read()
            if HERO_ART[slug] == 'sites':
                html, n = re.subn(r'<div class="hero__art" aria-hidden="true"><canvas data-hands></canvas></div>', lambda m: sites_strip(), html, count=1)
                html = html.replace('</head>', SITES_CSS + '\n</head>', 1)
            elif HERO_ART[slug] is None:
                html, n = re.subn(r'\s*<div class="hero__art" aria-hidden="true"><canvas data-hands></canvas></div>', '', html, count=1)
            else:
                art = open(os.path.join(ROOT, 'lab', HERO_ART[slug])).read().strip()
                html, n = re.subn(r'(<script type="text/plain" id="hands-data">).*?(</script>)',
                                  lambda m: m.group(1) + art + m.group(2), html, count=1, flags=re.S)
            assert n == 1, slug
            open(dst, 'w', encoding='utf-8').write(html)
    return set(PAGES)


# ------------------------------------------------------------------ FAQ : 8 à 10 questions par page
FAQ_KEEP = os.path.join(ROOT, 'lab', 'v2-faq.json')


def _norm(t):
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return re.sub(r'\s+', ' ', t.replace('’', "'")).strip().lower()


def trim_faq():
    """Garde dans la FAQ visible et dans les données FAQPage les questions listées dans lab/v2-faq.json.
    Échoue si une page de lab/v2 garde plus de 10 questions."""
    keep = {k: v for k, v in json.load(open(FAQ_KEEP, encoding='utf-8')).items() if not k.startswith('_')}
    n = 0
    for slug, idx in keep.items():
        p = os.path.join(ROOT, 'lab', 'v2', slug, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        a = s.index('id="faq"'); b = s.index('</section>', a)
        sec = s[a:b]
        items = re.findall(r'<details[^>]*>.*?</details>', sec, re.S)
        kept = [items[i] for i in idx]
        kept = [re.sub(r'^<details[^>]*>', '<details open>' if j == 0 else '<details>', d) for j, d in enumerate(kept)]
        first = sec.index(items[0]); last = sec.index(items[-1]) + len(items[-1])
        sec = sec[:first] + '\n        '.join(kept) + sec[last:]
        s = s[:a] + sec + s[b:]
        names = {_norm(re.search(r'<summary[^>]*>(.*?)</summary>', d, re.S).group(1)) for d in kept}

        def fix(m):
            d = json.loads(m.group(1))
            nodes = d.get('@graph', [d]) if isinstance(d, dict) else d
            for node in nodes:
                if isinstance(node, dict) and node.get('@type') == 'FAQPage':
                    me = node.get('mainEntity', [])
                    node['mainEntity'] = [q for q in me if _norm(q.get('name', '')) in names]
                    if len(node['mainEntity']) != len(kept):
                        raise SystemExit(f'FAQ {slug} : {len(node["mainEntity"])} questions structurées pour {len(kept)} visibles')
            return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, indent=2).replace('</', '<\\/') + '</script>'

        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                   lambda m: fix(m) if 'FAQPage' in m.group(1) else m.group(0), s, flags=re.S)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
    for p in glob.glob(os.path.join(ROOT, 'lab', 'v2', '*', 'index.html')):
        c = open(p, encoding='utf-8').read()
        if 'id="faq"' in c:
            a = c.index('id="faq"'); q = c[a:c.index('</section>', a)].count('<details')
            if q > 10:
                raise SystemExit(f'FAQ trop longue : {p} ({q} questions)')
    return n


# ------------------------------------------------------------------ articles du blog (modèle V2)
# Aperçu local : la page est reconstruite à partir de l'article généré (blog/articles/<slug>/).
# À la mise en ligne, ce gabarit est à porter dans le générateur du blog (scripts/generate-blog.cjs).
ARTICLES = sorted(d for d in os.listdir(os.path.join(ROOT, 'blog', 'articles'))
                  if os.path.isfile(os.path.join(ROOT, 'blog', 'articles', d, 'index.html')))   # tous les articles publiés
ARTICLE_CSS = r"""<style>
.aprog { position: fixed; left: 0; top: 0; z-index: 200; height: 2px; width: 100%; background: var(--fg); transform-origin: 0 50%; transform: scaleX(0); }
.arthero { padding: 112px 0 40px; }
.arthero__crumb { display: flex; flex-wrap: wrap; gap: 8px; font-size: 13px; line-height: 18px; color: var(--muted); }
.arthero__crumb a { color: var(--muted); text-decoration: none; }
.arthero__crumb a:hover { color: var(--fg); }
.arthero__tag { display: inline-block; margin-top: 20px; padding: 4px 10px; background: var(--card); border: 1px solid var(--divider); font-size: 13px; line-height: 18px; }
.arthero .h1 { margin: 16px 0 0; max-width: 980px; font-size: 48px; line-height: 54px; text-wrap: balance; }
.arthero__meta { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px; margin-top: 24px; font-size: 14px; line-height: 20px; color: var(--muted); }
.arthero__meta a { color: var(--fg); font-weight: 600; text-decoration: none; }
.arthero__meta i { margin-right: 4px; }
.artcover { margin-top: 40px; aspect-ratio: 21 / 9; overflow: hidden; background: var(--card); }
.artcover img { width: 100%; height: 100%; object-fit: cover; display: block; }
/* piste 1 : titre centré, couverture en points qui passe en couleur au défilement */
.arthero--p1 { padding-top: 120px; text-align: center; }
.arthero--p1 .arthero__crumb, .arthero--p1 .arthero__meta { justify-content: center; }
.arthero--p1 .h1 { margin: 20px auto 0; max-width: 940px; font-size: 54px; line-height: 60px; }
.arthero--p1 .artcover { position: relative; margin-top: 64px; }
.arthero--p1 .artcover canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; background: var(--bg); color: var(--fg); pointer-events: none; }
.artbody { padding: 64px 0 96px; background: var(--card); }
.artgrid { display: grid; grid-template-columns: 260px minmax(0, 860px); justify-content: space-between; gap: 64px; }
.arttoc { position: sticky; top: 104px; align-self: start; }
.arttoc__label { font-size: 13px; line-height: 18px; color: var(--muted); padding-bottom: 12px; border-bottom: 1px solid var(--fg); }
.arttoc ol { list-style: none; margin: 0; padding: 0; counter-reset: t; }
.arttoc li { counter-increment: t; border-bottom: 1px solid var(--divider); }
.arttoc ol a { display: grid; grid-template-columns: 24px 1fr; gap: 6px; padding: 10px 0; font-size: 13px; line-height: 18px; color: var(--muted); text-decoration: none; }
.arttoc ol a::before { content: counter(t, decimal-leading-zero); color: var(--divider); }
.arttoc ol a:hover, .arttoc ol a.is-on { color: var(--fg); }
.arttoc ol a.is-on::before { color: var(--fg); }
.arttoc__cta { margin-top: 28px; padding: 20px; background: var(--dark); color: var(--dark-fg); }
.arttoc__cta p { margin: 0 0 14px; font-size: 15px; line-height: 21px; font-weight: 600; }
.arttoc__cta .btn { width: 100%; justify-content: center; }
.arttoc__cta a.arttoc__more { display: block; margin-top: 12px; font-size: 13px; color: var(--dark-muted); text-decoration: none; }
.prose { font-size: 18px; line-height: 32px; color: #3c3c3c; }
.prose > :first-child { margin-top: 0; }
.prose h2 { margin: 72px 0 20px; font-size: 28px; line-height: 34px; font-weight: 600; letter-spacing: -0.03em; color: var(--fg); scroll-margin-top: 100px; }
.prose h3 { margin: 44px 0 12px; font-size: 19px; line-height: 26px; font-weight: 600; letter-spacing: -0.01em; color: var(--fg); scroll-margin-top: 100px; }
.prose p { margin: 0 0 26px; }
.prose ul, .prose ol { margin: 0 0 28px; padding-left: 22px; }
.prose li { margin: 10px 0; }
.prose li::marker { color: var(--muted); }
.prose a { color: var(--fg); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
.prose strong { color: var(--fg); }
.prose blockquote { margin: 36px 0; padding: 4px 0 4px 20px; border-left: 2px solid var(--fg); color: var(--fg); }
.prose .blog-table-wrap { margin: 32px 0 36px; overflow-x: auto; border: 1px solid var(--divider); }
.prose table { width: 100%; border-collapse: collapse; font-size: 14px; line-height: 20px; }
.prose th { text-align: left; padding: 12px 14px; background: var(--bg); color: var(--fg); font-weight: 600; border-bottom: 1px solid var(--divider); }
.prose td { padding: 12px 14px; border-top: 1px solid var(--divider); vertical-align: top; }
.prose img { max-width: 100%; height: auto; }
.prose pre { margin: 28px 0 32px; padding: 18px 20px; max-width: 100%; overflow-x: auto; background: var(--fg); color: var(--dark-fg); font-size: 13px; line-height: 20px; }
.prose pre code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; white-space: pre; }
.prose :not(.blog-table-wrap) > table { display: block; max-width: 100%; overflow-x: auto; }
.arthero .h1.h1--long { max-width: none; font-size: 34px; line-height: 40px; }
.artsum { margin: 0 0 40px; padding: 20px 22px; background: var(--bg); }
.artsum__label { margin: 0 0 12px !important; font-size: 13px; line-height: 18px; color: var(--muted); }
.artsum__actions { display: flex; flex-wrap: wrap; gap: 8px; }
.artsum__actions a { display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px; background: var(--card); border: 1px solid var(--divider); font-size: 14px; line-height: 18px; color: var(--fg); text-decoration: none !important; }
.artsum__actions a:hover { border-color: var(--fg); }
.artsum__actions img { width: 16px; height: 16px; }
.artcta { display: flex; align-items: center; justify-content: space-between; gap: 20px; margin: 40px 0; padding: 24px; background: var(--dark); color: var(--dark-fg); }
.artcta p { margin: 0; color: var(--dark-muted); font-size: 15px; line-height: 22px; }
.artcta p.artcta__title { margin-bottom: 4px; color: var(--dark-fg); font-size: 17px; line-height: 24px; font-weight: 600; }
.artcta .btn { flex: none; text-decoration: none !important; }
.artend { margin-top: 56px; padding: 32px; background: var(--dark); color: var(--dark-fg); }
.artend__tag { font-size: 13px; line-height: 18px; color: var(--dark-muted); }
.artend h2 { margin: 10px 0 12px !important; color: var(--dark-fg) !important; }
.artend p { color: var(--dark-muted); }
.artend__btns { display: flex; flex-wrap: wrap; align-items: center; gap: 16px; margin-top: 8px; }
.artend__btns a { text-decoration: none !important; }
.artend__btns a.artend__link { color: var(--dark-fg); font-size: 14px; text-decoration: underline !important; }
.artsrc { display: flex; align-items: center; gap: 20px; margin: 48px 0 0; padding: 24px 28px; background: var(--bg); border: 1px solid var(--divider); }
.artsrc__g { flex: none; display: grid; place-items: center; width: 56px; height: 56px; background: var(--card); border: 1px solid var(--divider); }
.artsrc__g svg { width: 28px; height: 28px; }
.artsrc__txt { flex: 1; min-width: 0; }
.prose .artsrc__txt p { margin: 0; font-size: 14px; line-height: 21px; color: var(--muted); }
.prose .artsrc__txt .artsrc__title { margin-bottom: 2px; font-size: 16px; line-height: 22px; font-weight: 600; color: var(--fg); }
.prose a.artsrc__btn { flex: none; display: inline-flex; align-items: center; gap: 10px; padding: 14px 20px; background: var(--card); border: 1px solid var(--fg); color: var(--fg); font-size: 15px; line-height: 20px; font-weight: 500; text-decoration: none; transition: background .2s, color .2s; }
.prose a.artsrc__btn:hover { background: var(--fg); color: var(--card); }
@media (max-width: 700px) { .artsrc { flex-wrap: wrap; padding: 20px; } .prose a.artsrc__btn { width: 100%; justify-content: center; } }
.artrel { padding: 80px 0; }
.artrel__grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 32px; }
.artrel__card { display: flex; flex-direction: column; background: var(--card); color: var(--fg); text-decoration: none; }
.artrel__img { aspect-ratio: 16 / 10; overflow: hidden; }
.artrel__img img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .5s ease; }
.artrel__card:hover .artrel__img img { transform: scale(1.04); }
.artrel__body { display: flex; flex-direction: column; gap: 10px; padding: 18px 20px 20px; flex: 1; }
.artrel__body h3 { margin: 0; font-size: 17px; line-height: 23px; font-weight: 600; letter-spacing: -0.01em; }
.artrel__meta { margin-top: auto; display: flex; justify-content: space-between; font-size: 13px; color: var(--muted); }
@media (max-width: 1000px) {
  .artgrid { grid-template-columns: minmax(0, 1fr); gap: 32px; }
  .arttoc { position: static; }
  .arttoc ol, .arttoc__cta { display: none; }
  .arttoc__label { border-bottom: 0; padding: 0; }
  .arttoc details summary { cursor: pointer; }
}
@media (max-width: 900px) {
  .arthero { padding: 92px 0 28px; }
  .arthero .h1, .arthero .h1.h1--long { font-size: 27px; line-height: 32px; }
  .arthero--p1 { padding-top: 96px; }
  .arthero--p1 .h1 { font-size: 28px; line-height: 33px; }
  .arthero--p1 .artcover { margin-top: 36px; }
  .artcover { aspect-ratio: 16 / 10; margin-top: 28px; }
  .artbody { padding: 40px 0 64px; }
  .prose { font-size: 17px; line-height: 29px; }
  .prose p { margin-bottom: 22px; }
  .prose h2 { font-size: 23px; line-height: 29px; margin-top: 56px; }
  .artcta { flex-direction: column; align-items: flex-start; }
  .artrel__grid { grid-template-columns: minmax(0, 1fr); }
}
</style>"""


def p_article(sh, slug, variant=None):
    page = live('blog/articles/' + slug)
    m = page[page.index('<main'):page.index('</main>')]
    title = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    tag = text(first(r'<p class="section-tag[^"]*">(.*?)</p>', m))
    meta = first(r'<p class="blog-article-meta">(.*?)</p>', m)
    author = first(r'(<a class="blog-article-meta__author"[^>]*>.*?</a>)', meta).replace('class="blog-article-meta__author" ', '')
    dur = text(first(r'</i>\s*([^<]*?)\s*<span', meta))
    times = re.findall(r'<time[^>]*>.*?</time>', meta)
    date = times[0] if times else ''
    upd = (f'<span aria-hidden="true">·</span><span>Mis à jour le {times[1]}</span>' if len(times) > 1 else '')
    cover = first(r'<div class="blog-article-cover[^"]*">\s*(<img[^>]*>)', m)
    cover = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', cover)
    a0 = m.index('<article class="blog-article-content"'); a1 = m.index('>', a0) + 1
    body = m[a1:m.index('</article>', a1)]
    # résumé IA
    def summ(mm):
        links = re.findall(r'<a [^>]*href="([^"]+)"[^>]*aria-label="([^"]*)"[^>]*>\s*(<img[^>]*>)\s*<span[^>]*>(.*?)</span>', mm.group(0), re.S)
        btns = ''.join(f'<a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="{esc(al)}">{im}<span>{lab}</span></a>' for h, al, im, lab in links)
        return f'<div class="artsum"><p class="artsum__label">{text(first(r"<p class=\"blog-ai-summary__label\">(.*?)</p>", mm.group(0)))}</p><div class="artsum__actions">{btns}</div></div>'
    body = re.sub(r'<div class="blog-ai-summary">.*?</div>\s*</div>', summ, body, count=1, flags=re.S)
    # appels à l'action dans le texte
    def icta(mm):
        t = first(r'<p class="blog-inline-cta__title">(.*?)</p>', mm.group(0)); p = first(r'</p>\s*<p>(.*?)</p>', mm.group(0))
        href = first(r'<a [^>]*href="([^"]+)"', mm.group(0))
        return (f'<aside class="artcta" aria-label="Réserver un appel"><div><p class="artcta__title">{t}</p><p>{p}</p></div>'
                f'<a class="btn btn--light" href="{href}">Réserver un appel <i class="fa-solid fa-arrow-right"></i></a></aside>')
    body = re.sub(r'<aside class="blog-inline-cta".*?</aside>', icta, body, flags=re.S)
    def scta(mm):
        g = mm.group(0)
        return (f'<aside class="artend" aria-label="Accompagnement MSD Media"><div class="artend__tag">{first(r"<p class=\"blog-service-cta__tag\">(.*?)</p>", g)}</div>'
                f'<h2>{first(r"<h2>(.*?)</h2>", g)}</h2><p>{first(r"</h2>\s*<p>(.*?)</p>", g)}</p>'
                f'<div class="artend__btns"><a class="btn btn--light" href="/tarifs/">Voir les offres <i class="fa-solid fa-arrow-right"></i></a>'
                f'<a class="artend__link" href="#contact">ou réserver un appel de 30 min</a></div></aside>')
    body = re.sub(r'<aside class="blog-service-cta".*?</aside>', scta, body, flags=re.S)
    def psrc(mm):   # « sources préférées » : vraie carte avec bouton blanc
        g = mm.group(0); href = first(r'href="([^"]+)"', g); svg = first(r'(<svg.*?</svg>)', g); lab = text(first(r'<span>(.*?)</span>', g))
        return (f'<aside class="artsrc"><span class="artsrc__g">{svg}</span><div class="artsrc__txt"><p class="artsrc__title">{lab}</p>'
                f'<p>Vous verrez plus souvent nos articles dans vos résultats Google.</p></div>'
                f'<a class="artsrc__btn" href="{href}" target="_blank" rel="noopener noreferrer">Ajouter à mes sources <i class="fa-solid fa-arrow-right"></i></a></aside>')
    body = re.sub(r'<aside class="blog-preferred-source">.*?</aside>', psrc, body, count=1, flags=re.S)
    body = body.replace('href="/reserver-un-appel/"', 'href="#contact"')
    # sommaire
    heads = [(i, text(h)) for i, h in re.findall(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)]
    toc = ''.join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in heads)
    rel = block(m, cls='blog-related')
    cards = ''
    for href, img, h3, d, tg in re.findall(r'<a class="blog-card" href="([^"]+)">\s*(<img[^>]*>).*?<h3[^>]*>(.*?)</h3>.*?</i>\s*([^<]*?)</span>\s*<span class="blog-card__tag">(.*?)</span>', rel, re.S):
        cards += (f'<a class="artrel__card" href="{href}"><span class="artrel__img">{img}</span><span class="artrel__body"><h3>{h3}</h3>'
                  f'<span class="artrel__meta"><span>{text(tg)}</span><span>{text(d)}</span></span></span></a>')
    dots = '<canvas data-dots aria-hidden="true"></canvas>' if variant == 'p1' else ''
    cover_html = f'<div class="artcover">{dots}{cover}</div>' if cover else ''
    hero_ = f"""<div class="aprog" aria-hidden="true"></div>
  <section class="arthero{' arthero--p1' if variant == 'p1' else ''}">
    <div class="wrap">
      <nav class="arthero__crumb" aria-label="Fil d'Ariane"><a href="/blog/">Blog</a><span aria-hidden="true">/</span><span>{esc(tag)}</span></nav>
      <span class="arthero__tag">{esc(tag)}</span>
      <h1 class="h1{' h1--long' if len(title) > 100 else ''}">{re.sub(r' ([:?!;])', '\u00a0\\1', esc(title))}</h1>
      <div class="arthero__meta"><span>Par {author}</span><span aria-hidden="true">·</span><span><i class="fa-regular fa-clock" aria-hidden="true"></i>{esc(dur)} de lecture</span><span aria-hidden="true">·</span><span>Publié le {date}</span>{upd}</div>
      {cover_html}
    </div>
  </section>"""
    main = f"""<section class="artbody">
    <div class="wrap artgrid">
      <aside class="arttoc"><div class="arttoc__label">Sommaire</div><ol>{toc}</ol>
        <div class="arttoc__cta"><p>Un site qui transforme vos visiteurs en clients</p><a class="btn btn--light" href="#contact">Réserver un appel</a><a class="arttoc__more" href="/tarifs/">Voir les offres →</a></div></aside>
      <article class="prose">{body}</article>
    </div>
  </section>"""
    related = f"""<section class="artrel">
    <div class="wrap"><h2 class="h2">Articles liés</h2><div class="artrel__grid">{cards}</div></div>
  </section>""" if cards else ''
    js = """<script>
(function () {   // piste 1 : la couverture apparaît en trame de points, puis la photo en couleur au défilement
  var cv = document.querySelector('canvas[data-dots]'); if (!cv) return;
  var img = cv.parentNode.querySelector('img'), box = cv.parentNode;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { cv.remove(); return; }
  var ctx = cv.getContext('2d'), lum = null, COLS = 0, ROWS = 0;
  function sample() {
    var r = box.getBoundingClientRect(), iw = img.naturalWidth, ih = img.naturalHeight; if (!iw) return;
    COLS = r.width < 600 ? 90 : 160; ROWS = Math.round(COLS * r.height / r.width);
    var sc = Math.max(r.width / iw, r.height / ih), cw = r.width / sc, ch = r.height / sc;   // recadrage identique à object-fit: cover
    var o = document.createElement('canvas'); o.width = COLS; o.height = ROWS;
    var oc = o.getContext('2d'); oc.drawImage(img, (iw - cw) / 2, (ih - ch) / 2, cw, ch, 0, 0, COLS, ROWS);
    try { var d = oc.getImageData(0, 0, COLS, ROWS).data; } catch (e) { cv.remove(); return; }
    lum = new Float32Array(COLS * ROWS);
    for (var i = 0; i < lum.length; i++) lum[i] = (d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11) / 255;
    draw();
  }
  function draw() {
    if (!lum) return;
    var r = box.getBoundingClientRect(), dpr = window.devicePixelRatio || 1, C = Math.max(2, Math.round(r.width * dpr / COLS));
    cv.width = COLS * C; cv.height = ROWS * C;
    ctx.fillStyle = getComputedStyle(cv).color;
    for (var y = 0; y < ROWS; y++) for (var x = 0; x < COLS; x++) {
      var k = Math.max(0, Math.min(1, (.9 - lum[y * COLS + x]) / .72)), s = Math.round(C * .92 * Math.sqrt(k));   // murs clairs = pas de point
      if (s >= 1) ctx.fillRect(x * C + (C - s) / 2, y * C + (C - s) / 2, s, s);
    }
  }
  var top0 = null;
  function onScroll() {
    var r = box.getBoundingClientRect(); if (top0 === null) top0 = r.top + scrollY;
    var p = Math.min(1, Math.max(0, scrollY / Math.max(160, Math.min(innerHeight * .5, top0 - 80))));
    cv.style.opacity = (1 - p * p * (3 - 2 * p)).toFixed(3);
  }
  if (img.complete) sample(); else img.addEventListener('load', sample);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var rz; addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(sample, 150); });
})();
</script>
<script>
(function () {
  var bar = document.querySelector('.aprog'), art = document.querySelector('.prose');
  var links = [].slice.call(document.querySelectorAll('.arttoc ol a'));
  var heads = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  function on() {
    var r = art.getBoundingClientRect(), h = innerHeight;
    bar.style.transform = 'scaleX(' + Math.min(1, Math.max(0, (h * .3 - r.top) / (r.height - h * .4))) + ')';
    var k = -1; heads.forEach(function (el, i) { if (el && el.getBoundingClientRect().top < 140) k = i; });
    links.forEach(function (a, i) { a.classList.toggle('is-on', i === k); });
  }
  addEventListener('scroll', on, { passive: true }); on();
})();
</script>"""
    return [ARTICLE_CSS, hero_, main, related, sh.sec(sid='contact'), js]


def build_articles(rewrite_links):
    sh = Shell(EXTRA_CSS)
    import shutil
    fails = []
    for slug in ARTICLES:
        if slug == 'site-internet-medecin-specialiste':
            # piste 1 (titre centré, couverture en points) : page de comparaison <slug>-piste1
            sh.write('blog/articles/' + slug, '\n\n  '.join(p for p in p_article(sh, slug, 'p1') if p), rewrite_links)
            src = os.path.join(OUT, 'blog/articles', slug); dst = src + '-piste1'
            shutil.rmtree(dst, ignore_errors=True); shutil.move(src, dst)
        try:
            parts = p_article(sh, slug)
        except Exception as e:
            fails.append(f'{slug}: {e!r}'[:200]); continue
        sh.write('blog/articles/' + slug, '\n\n  '.join(p for p in parts if p), rewrite_links)
    for f in fails:
        print('  article non converti :', f)
    return len(ARTICLES) - len(fails)
