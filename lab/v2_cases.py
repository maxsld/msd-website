"""Études de cas V2 (realisations/<slug>/) : le texte de la page en ligne, mis en scène dans le design V2.

Rien n'est réécrit : titres, paragraphes, chiffres, citations et livrables viennent de la page V1.
La mise en forme ajoute seulement des composants (fiche projet, chiffres clés, citation, livrables en cartes).
"""
import html as H
import os
import posixpath
import re
import shutil
from urllib.parse import urlparse

from v2_sectors import OUT, ROOT, Shell, esc
import v2_case_video as CV
import v2_pages as P

# Études de cas avec la vidéo du site qui défile dans le hero, et instant de départ en secondes (l'image de l'affiche).
# Retirer une ligne = la page (FR et EN) reprend son image. Fichiers : assets/video/realisations/<slug>-*.
VIDEOS = {
    'nation-startup': 3.2,
    'agence-3xl': 3.3333,
    'marie-troccaz': 3.6,
    'maxime-sciare': 3.4333,
    'laurence-daien-maestripieri': 3.3333,
    'aristoi-academia': 3.0667,
    'em-motors': 3.3,
    # Merz : accord du client confirmé par Maxens le 2026-12-28
    'merz-ultherapy-prime': 3.6667,
    'merz-radiesse': 3.5333,
    'merz-belotero': 4.3333,
}

CASES = sorted(d for d in os.listdir(os.path.join(ROOT, 'realisations'))
               if os.path.isfile(os.path.join(ROOT, 'realisations', d, 'index.html')))


def text(h):
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', h or ''))).strip()


def first(p, s, flags=re.S):
    m = re.search(p, s, flags)
    return m.group(1) if m else ''


def slugify(t):
    t = text(t).lower()
    for a, b in (('àâä', 'a'), ('éèêë', 'e'), ('îï', 'i'), ('ôö', 'o'), ('ùûü', 'u'), ('ç', 'c')):
        for c in a:
            t = t.replace(c, b)
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60]


def cards_index():
    """Image (mockup photo d'origine) et accroche de chaque réalisation, prises sur la page /realisations/ en ligne."""
    s = open(os.path.join(ROOT, 'realisations', 'index.html'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'<a[^>]+href="[^"]*realisations/([a-z0-9-]+)/"[^>]*>(.*?)</a>', s, re.S):
        img = re.search(r'<img[^>]*src="([^"]+)"', m.group(2))
        if not img:
            continue
        # chemin relatif à /realisations/ -> chemin absolu (la carte est reprise sur chaque étude de cas)
        img = re.match(r'(.*)', img.group(1) if img.group(1).startswith(('/', 'http')) else
                       posixpath.normpath(posixpath.join('/realisations/', img.group(1))))
        h = first(r'<h3[^>]*>(.*?)</h3>', m.group(2))
        p = first(r'<p[^>]*>(.*?)</p>', m.group(2))
        if h:   # la seconde liste (cartes avec titre) a les mockups photo
            out[m.group(1)] = {'img': img.group(1), 'title': text(h), 'desc': text(p)}
        else:
            out.setdefault(m.group(1), {'img': img.group(1), 'title': '', 'desc': text(p)})
    return out


VAL = re.compile(r'^((?:&lt;|<|>)?\s?\d[\d,./]*\s?(?:/100|s|Ko|Mo|%|jours ouvrés|jours)?)')
NUM = re.compile(r'^((?:Top |\+|1re|-)?\s?[\d][\d\s,.]*\s?(?:re|er|e|%|/100|s|Ko|Mo)?|1re|Top \d+)\s+(.*)$')


def key_figures(res_html, table_html, brief_html):
    """Jusqu'à 4 chiffres clés, recopiés de la page : tableau Avant / Après, puis liste « Résultats », puis « En bref »."""
    figs = []
    if table_html and re.search(r'<th>\s*Avant\s*</th>', table_html):
        for lab, a, b in re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', table_html, re.S):
            a, b, lab = text(a), text(b), text(lab)
            if a == b or len(b) > 22 or not re.search(r'\d', b):
                continue
            if a in ('—', '-', '–'):        # pas de valeur « avant » : on montre seulement le résultat
                figs.append({'big': b, 'label': lab})
            elif re.search(r'\d', a) and len(a) <= 22:
                figs.append({'big': b, 'from': a, 'label': lab})
            else:
                continue
            if len(figs) == 4:
                break
        if figs:
            return figs
    for li in re.findall(r'<li>(.*?)</li>', res_html or '', re.S):
        t = text(li)
        if ' : ' in t:
            lab, val = t.split(' : ', 1)
            m = VAL.match(val)
            if not m:
                continue
            big, rest = m.group(1).strip(), val[m.end():].strip(' —')
            rest = re.sub(r'\s*—\s*', ' · ', rest)
            figs.append({'big': big, 'label': lab + (' ' + rest if rest else '')})
        else:
            main, _, rest = t.partition(' — ')
            m = NUM.match(main)
            if not m:
                continue
            figs.append({'big': m.group(1).strip(), 'label': m.group(2) + (' · ' + rest if rest else '')})
        if len(figs) == 4:
            break
    if figs:
        return figs
    for li in re.findall(r'<li>(.*?)</li>', brief_html or '', re.S):
        lab = text(first(r'<strong>(.*?)</strong>', li))
        m = re.search(r'de (.+?) à (.+?)(?:/100)?(?: sur | de |,|\.|$)', text(li))
        if lab and m and len(m.group(2)) < 16 and re.search(r'\d', m.group(1)) and re.search(r'\d', m.group(2)):
            big = m.group(2) + ('/100' if '/100' in text(li) else '')
            figs.append({'big': big, 'from': m.group(1), 'label': lab})
        if len(figs) == 4:
            break
    return figs


def section(body, titles):
    for t in titles:
        m = re.search(r'(<h2[^>]*>\s*' + re.escape(t) + r'\s*</h2>)(.*?)(?=<h2|\Z)', body, re.S)
        if m:
            return m
    return None


# Image du hero : le visuel navigateur + téléphone de la page en ligne (*-hero.webp).
# Agence 3XL : recomposé avec des captures en 1536 et 414 px pour un titre sur 2 lignes.
# Sert quand la page n'a pas de vidéo (voir VIDEOS).
HERO_OVERRIDE = {'agence-3xl': '/lab/v2-art/cases/agence-3xl-hero.webp'}

def p_case(sh, slug, idx):
    page = open(os.path.join(ROOT, 'realisations', slug, 'index.html'), encoding='utf-8').read()
    m = page[page.index('<main'):page.index('</main>')]
    h1 = first(r'<h1[^>]*>(.*?)</h1>', m)
    h1 = re.sub(r'</?span[^>]*>', '', h1).strip()
    client, _, produit = re.sub(r'\s+(?:—|&nbsp;·|·)\s*', '\n', text(h1), count=1).partition('\n')
    desc = first(r'<p class="case-study-hero-description">(.*?)</p>', m)
    live = first(r'case-study-open-preview" href="([^"]+)"', m)
    hero_img = first(r'(<img[^>]*class="case-study-detail-image"[^>]*>)', m)
    hero_img = re.sub(r'\sloading="[^"]*"', ' loading="eager"', hero_img)
    status = text(first(r'<[a-z]+ class="case-study-status-tag[^"]*"[^>]*>(.*?)</', m))
    a0 = m.index('<article class="blog-article-content'); a1 = m.index('>', a0) + 1
    body = m[a1:m.rindex('</article>')]

    # appel à l'action de fin : on garde le premier bouton (page métier ou offre liée)
    band = first(r'(<div class="case-study-cta-band">.*?</div>)', body)
    rel_href, rel_label = '', ''
    bm = re.search(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', band, re.S)
    if bm and 'reserver' not in bm.group(1):
        rel_href, rel_label = bm.group(1), text(bm.group(2))
    body = body.replace(band, '')

    # résumé IA
    def summ(mm):
        g = mm.group(0)
        links = re.findall(r'<a [^>]*href="([^"]+)"[^>]*aria-label="([^"]*)"[^>]*>\s*(<img[^>]*>)\s*<span[^>]*>(.*?)</span>', g, re.S)
        btns = ''.join(f'<a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="{esc(al)}">{im}<span>{lab}</span></a>' for h, al, im, lab in links)
        return (f'<div class="artsum"><p class="artsum__label">{text(first(r"<p class=\"blog-ai-summary__label\">(.*?)</p>", g))}</p>'
                f'<p class="artsum__text">{text(first(r"<p class=\"case-study-ai-summary__text\">(.*?)</p>", g))}</p><div class="artsum__actions">{btns}</div></div>')
    body = re.sub(r'<div class="blog-ai-summary[^"]*">.*?</div>\s*</div>', summ, body, count=1, flags=re.S)

    # ancres des titres (pour le sommaire)
    def hid(mm):
        attrs, inner = mm.group(1), mm.group(2)
        if 'id="' not in attrs:
            attrs += f' id="{slugify(inner)}"'
        return f'<h2{attrs}>{inner}</h2>'
    body = re.sub(r'<h2([^>]*)>(.*?)</h2>', hid, body, flags=re.S)

    res = section(body, ['Résultats mesurés', 'Résultats'])
    brief = section(body, ['En bref'])
    table = first(r'(<table class="blog-table">.*?</table>)', res.group(2)) if res else ''
    figs = key_figures(res.group(2) if res else '', table, brief.group(2) if brief else '')

    # « En bref » : carte grise
    if brief:
        body = body.replace(brief.group(0), f'{brief.group(1)}<div class="cbrief">{brief.group(2).strip()}</div>\n', 1)
    # tableaux Avant / Après : colonne « Après » mise en avant
    body = body.replace('<table class="blog-table">', '<table class="blog-table ctable">')
    # citation du client
    q = section(body, ["Ce qu'en dit le client", "Ce qu'en dit la cliente"])
    if q:
        inner = q.group(2)
        inner = re.sub(r'<blockquote>\s*<p>(.*?)</p>\s*</blockquote>', r'<blockquote class="cquote__text"><p>\1</p></blockquote>', inner, flags=re.S)
        body = body.replace(q.group(0), f'{q.group(1)}<div class="cquote">{inner.strip()}</div>\n', 1)
    # livrables : cartes numérotées
    lv = section(body, ['Livrables'])
    if lv:
        items = re.findall(r'<li>(.*?)</li>', lv.group(2), re.S)
        rest = re.sub(r'<ul>.*?</ul>', '', lv.group(2), count=1, flags=re.S)
        grid = ''.join(f'<li><span>{i + 1:02d}</span><p>{it.strip()}</p></li>' for i, it in enumerate(items))
        body = body.replace(lv.group(0), f'{lv.group(1)}<ol class="cdeliv">{grid}</ol>{rest}', 1)
    body = body.replace('<p class="case-study-sisters">', '<p class="csisters">')
    body = body.replace('href="https://msd-media.com/reserver-un-appel/"', 'href="#contact"').replace('href="/reserver-un-appel/"', 'href="#contact"')

    heads = [(i, text(h)) for i, h in re.findall(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)]
    toc = ''.join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in heads)

    dom = urlparse(live).netloc.replace('www.', '') + urlparse(live).path.rstrip('/') if live else ''
    deliv_n = len(re.findall(r'<li>', lv.group(2))) if lv else 0
    deliv_days = ''
    for t in re.findall(r'<li>(.*?)</li>', res.group(2) if res else '', re.S):
        mm = re.match(r'Livraison\s*:\s*(\d+ jours ouvrés)', text(t))
        if mm:
            deliv_days = mm.group(1)
    card = CARDS.get(slug, {})
    kind = text(first(r'^(.*?)$', card.get('kind', '')))
    facts = [('Client', esc(client))]
    if KIND.get(slug):
        facts.append(('Projet', KIND[slug]))
    if deliv_days:
        facts.append(('Livraison', deliv_days))
    if deliv_n:
        facts.append(('Livrables', f'{deliv_n} éléments'))
    if live:
        facts.append(('En ligne', f'<a href="{live}" target="_blank" rel="noopener noreferrer">{esc(dom)} ↗</a>'))
    facts_html = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)

    figs_html = ''
    if figs:
        cells = ''.join(
            f'<div class="cfigs__cell">{"<span class=cfigs__from>" + esc(f["from"]) + " →</span>" if f.get("from") else ""}'
            f'<strong>{esc(f["big"])}</strong><span>{esc(f["label"])}</span></div>' for f in figs)
        figs_html = f"""<section class="cfigs">
    <div class="wrap"><div class="cfigs__head"><span>Résultats clés</span><a href="#{res and re.search(r'id="([^"]+)"', res.group(1)).group(1) or ''}">Le détail des mesures ↓</a></div>
      <div class="cfigs__grid cfigs__grid--{len(figs)}">{cells}</div></div>
  </section>"""

    status_html = f'<p class="chero__status">{esc(status)}</p>' if status else ''
    if slug in HERO_OVERRIDE:
        hero_img = re.sub(r'src="[^"]*"', f'src="{HERO_OVERRIDE[slug]}"', hero_img, count=1)
    hero_img = re.sub(r'\sclass="[^"]*"', ' class="chero__img"', hero_img, count=1)
    show = f'<figure class="cshow">{hero_img}</figure>'
    if slug in VIDEOS:
        absent = CV.missing(ROOT, slug)
        if absent:
            print(f'  {slug} : image gardée, vidéo incomplète ({", ".join(absent)})')
        else:
            show = CV.case_video(slug, VIDEOS[slug], client, produit, 'en' if '<html lang="en"' in page else 'fr')
    hero_ = f"""<div class="aprog" aria-hidden="true"></div>
  <section class="chero">
    <div class="wrap">
      <nav class="arthero__crumb" aria-label="Fil d'Ariane"><a href="/realisations/">Réalisations</a><span aria-hidden="true">/</span><span>{esc(client)}</span></nav>
      <div class="chero__grid">
        <div>
          <span class="arthero__tag">Étude de cas{(' · ' + KIND[slug]) if KIND.get(slug) else ''}</span>
          <h1 class="h1">{h1}</h1>
        </div>
        <div class="chero__side">
          <p class="chero__lead">{desc}</p>
          <div class="chero__btns">{f'<a class="btn btn--dark" href="{live}" target="_blank" rel="noopener noreferrer">Voir le site en ligne <i class="fa-solid fa-arrow-up-right-from-square"></i></a>' if live else ''}<a class="btn btn--outline" href="#contact">Réserver un appel</a></div>
          {status_html}
        </div>
      </div>
      {show}
    </div>
  </section>"""

    end = f"""<aside class="artend" aria-label="Votre projet">
        <div class="artend__tag">Un projet similaire ?</div>
        <h2>Parlons de votre projet.</h2>
        <p>Un appel de 30 minutes en visio pour comprendre votre projet et vous donner un devis précis.</p>
        <div class="artend__btns"><a class="btn btn--light" href="#contact">Réserver un appel <i class="fa-solid fa-arrow-right"></i></a>{f'<a class="artend__link" href="{rel_href}">{esc(rel_label)}</a>' if rel_href else ''}</div>
      </aside>"""
    main = f"""<section class="artbody">
    <div class="wrap artgrid">
      <aside class="arttoc"><div class="arttoc__label">L'étude de cas</div><ol>{toc}</ol>
        <div class="arttoc__cta"><p>Un site qui transforme vos visiteurs en clients</p><a class="btn btn--light" href="#contact">Réserver un appel</a><a class="arttoc__more" href="/tarifs/">Voir les offres →</a></div></aside>
      <article class="prose cprose">{body}{end}</article>
    </div>
  </section>"""

    # trois autres réalisations (dans l'ordre de la page réalisations)
    order = [s for s in ORDER if s != slug and s in CASES and s != 'celeritup']
    start = ORDER.index(slug) if slug in ORDER else 0
    nxt = [order[(start + k) % len(order)] for k in range(3)]
    rel = ''.join(
        f'<a class="artrel__card" href="/realisations/{s}/"><span class="artrel__img"><img src="{CARDS[s]["img"]}" alt="" loading="lazy" decoding="async"></span>'
        f'<span class="artrel__body"><h3>{esc(CARDS[s]["title"] or s)}</h3><span class="artrel__meta"><span>{esc(CARDS[s]["desc"])}</span></span></span></a>'
        for s in nxt if s in CARDS)
    related = f"""<section class="artrel crel">
    <div class="wrap"><div class="crel__head"><h2 class="h2">D'autres réalisations</h2><a class="btn btn--outline" href="/realisations/">Toutes les réalisations</a></div><div class="artrel__grid">{rel}</div></div>
  </section>"""
    return [P.ARTICLE_CSS, CASE_CSS, hero_, figs_html, main, related, sh.sec(cls='mq') if slug.startswith('merz') else '', sh.sec(sid='contact'), CASE_JS]


KIND = {
    'merz-ultherapy-prime': 'Landing page', 'merz-radiesse': 'Landing page', 'merz-belotero': 'Landing page',
    'nation-startup': 'Pré-lancement', 'agence-3xl': 'Site vitrine', 'marie-troccaz': 'Site vitrine',
}
CARDS, ORDER = {}, []

CASE_CSS = r"""<style>
.chero { padding: 112px 0 0; }
.chero__grid { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: 32px 72px; align-items: end; margin-top: 20px; }
.chero .h1 { margin: 16px 0 0; font-size: 60px; line-height: 64px; text-wrap: balance; }
.chero__lead { margin: 0; font-size: 17px; line-height: 27px; color: var(--muted); }
.chero__btns { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px; }
.chero__btns .btn i { font-size: 12px; }
.chero__status { margin: 16px 0 0; font-size: 13px; line-height: 18px; color: var(--muted); }
.chero__status::before { content: ""; display: inline-block; width: 6px; height: 6px; margin-right: 8px; background: var(--muted); vertical-align: 2px; }
.cshow { margin: 56px 0 0; }
.cshow img { display: block; width: 100%; height: auto; }
.cfigs { margin-top: 72px; padding: 56px 0 60px; background: var(--dark); color: var(--dark-fg); }
.cfigs__head { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; font-size: 13px; line-height: 18px; color: var(--dark-muted); }
.cfigs__head a { color: var(--dark-fg); text-decoration: none; }
.cfigs__head a:hover { text-decoration: underline; text-underline-offset: 3px; }
.cfigs__grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-top: 28px; border-top: 1px solid var(--dark-line); }
.cfigs__grid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.cfigs__grid--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.cfigs__grid--1 { grid-template-columns: minmax(0, 1fr); }
.cfigs__cell { display: flex; flex-direction: column; gap: 10px; padding: 28px 28px 0 0; }
.cfigs__cell + .cfigs__cell { padding-left: 28px; border-left: 1px solid var(--dark-line); }
.cfigs__cell strong { font-size: 44px; line-height: 48px; font-weight: 600; letter-spacing: -0.035em; color: var(--dark-fg); }
.cfigs__cell > span:last-child { font-size: 14px; line-height: 20px; color: var(--dark-muted); }
.cfigs__from { font-size: 13px; line-height: 18px; color: var(--dark-muted); text-decoration: line-through; text-decoration-color: rgba(157,157,157,.6); }
.cfigs + .artbody { padding-top: 88px; }
.cprose .cbrief { margin: 0 0 8px; padding: 24px 28px; background: var(--bg); border-left: 2px solid var(--fg); }
.cprose .cbrief > :last-child { margin-bottom: 0; }
.cprose .cbrief li { margin: 8px 0; }
.cprose .ctable td:last-child, .cprose .ctable th:last-child { font-weight: 600; color: var(--fg); background: rgba(35,35,35,.035); }
.cprose .cquote { margin: 8px 0 24px; padding: 40px 44px; background: var(--dark); color: var(--dark-fg); }
.cprose .cquote__text { margin: 0; padding: 0; border: 0; color: var(--dark-fg); }
.cprose .cquote__text p { margin: 0; font-size: 24px; line-height: 34px; font-weight: 500; letter-spacing: -0.02em; color: var(--dark-fg); }
.cprose .cquote p:not(.cquote__text p) { margin: 20px 0 0; font-size: 14px; line-height: 20px; color: var(--dark-muted); }
.cprose .cquote strong { color: var(--dark-fg); }
.cprose .cquote .case-study-video { margin: 0 0 24px; }
.cprose .case-study-video { margin: 24px 0; aspect-ratio: 16 / 9; background: #000; }
.cprose .case-study-video iframe { display: block; width: 100%; height: 100%; border: 0; }
.cprose .case-study-video figcaption { display: none; }
.cprose .cdeliv { list-style: none; margin: 0 0 28px; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); border-top: 1px solid var(--divider); border-left: 1px solid var(--divider); }
.cprose .cdeliv li { display: flex; gap: 16px; margin: 0; padding: 18px 20px; border-right: 1px solid var(--divider); border-bottom: 1px solid var(--divider); }
.cprose .cdeliv li span { flex: none; font-size: 13px; line-height: 24px; color: var(--muted); font-variant-numeric: tabular-nums; }
.cprose .cdeliv li p { margin: 0; font-size: 15px; line-height: 24px; color: var(--fg); }
.cprose .csisters { padding-top: 24px; border-top: 1px solid var(--divider); font-size: 16px; line-height: 27px; }
.cprose .artsum__text { margin: 6px 0 0; font-size: 14px; line-height: 21px; color: var(--muted); }
.cprose .ba-side { margin: 8px 0 28px; }
.cprose .ba-side__grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.cprose .ba-side__label { margin: 0 0 8px; font-size: 13px; line-height: 18px; font-weight: 600; color: var(--fg); }
.cprose .ba-side__frame { border: 1px solid var(--divider); background: var(--card); max-height: 520px; overflow: hidden; }
.cprose .ba-side__img { display: block; width: 100%; height: auto; }
.cprose .ba-side__caption { margin-top: 10px; font-size: 13px; line-height: 19px; color: var(--muted); }
.cprose figure { margin: 24px 0; }
.cprose figure img { display: block; max-width: 100%; height: auto; border: 1px solid var(--divider); }
.cprose figcaption { margin-top: 10px; font-size: 13px; line-height: 19px; color: var(--muted); }
.crel__head { display: flex; justify-content: space-between; align-items: end; gap: 24px; }
.crel__head .h2 { margin: 0; }
.crel .artrel__grid { margin-top: 32px; }
@media (max-width: 1100px) { .chero .h1 { font-size: 48px; line-height: 52px; } .cfigs__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .cfigs__cell:nth-child(3) { padding-left: 0; border-left: 0; } }
@media (max-width: 900px) {
  .chero { padding-top: 92px; }
  .chero__grid { grid-template-columns: minmax(0, 1fr); gap: 20px; }
  .chero .h1 { font-size: 34px; line-height: 38px; }
  .cshow { margin-top: 32px; }
  .cfigs { margin-top: 48px; padding: 40px 0 44px; }
  .cfigs__cell strong { font-size: 32px; line-height: 36px; }
  .cfigs__cell, .cfigs__cell + .cfigs__cell { padding: 20px 16px 0 0; border-left: 0; }
  .cfigs__cell:nth-child(even) { padding-left: 16px; border-left: 1px solid var(--dark-line); }
  .cfigs__grid--1 .cfigs__cell { padding-left: 0; border-left: 0; }
  .cfigs + .artbody { padding-top: 56px; }
  .cprose .cquote { padding: 28px 24px; }
  .cprose .cquote__text p { font-size: 19px; line-height: 28px; }
  .cprose .cdeliv { grid-template-columns: minmax(0, 1fr); }
  .cprose .ba-side__grid { grid-template-columns: minmax(0, 1fr); }
  .crel__head { flex-direction: column; align-items: start; }
}
</style>"""

CASE_JS = """<script>
(function () {   // sommaire : section en cours de lecture, et barre de progression
  var bar = document.querySelector('.aprog'), art = document.querySelector('.prose');
  var links = [].slice.call(document.querySelectorAll('.arttoc ol a'));
  var heads = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  function on() {
    var h = innerHeight, r = art.getBoundingClientRect();
    if (bar) bar.style.transform = 'scaleX(' + Math.min(1, Math.max(0, (h * .3 - r.top) / (r.height - h * .4))) + ')';
    var cur = -1; heads.forEach(function (el, i) { if (el && el.getBoundingClientRect().top < h * .35) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle('is-active', i === cur); });
  }
  addEventListener('scroll', on, { passive: true }); on();
})();
</script>"""


def build_cases(rewrite_links):
    global CARDS, ORDER
    CARDS = cards_index()
    s = open(os.path.join(ROOT, 'realisations', 'index.html'), encoding='utf-8').read()
    ORDER = []
    for m in re.finditer(r'realisations/([a-z0-9-]+)/"', s):
        if m.group(1) not in ORDER:
            ORDER.append(m.group(1))
    sh = Shell(P.EXTRA_CSS)
    done, fails = 0, []
    for i, slug in enumerate(CASES):
        try:
            parts = p_case(sh, slug, i)
        except Exception as e:
            fails.append(f'{slug}: {e!r}'[:200])
            continue
        sh.write('realisations/' + slug, '\n\n  '.join(p for p in parts if p), rewrite_links)
        done += 1
    for f in fails:
        print('  étude de cas non convertie :', f)
    return done
