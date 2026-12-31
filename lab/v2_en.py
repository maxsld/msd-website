"""Site anglais au modèle V2 (lab/v2/en/...).

Principe :
- l'accueil V2 est traduit avec le dictionnaire lab/v2_en_dict.py (menu, pied de page, sections communes) ;
- chaque page anglaise passe par le même générateur que la page française correspondante, mais lit la page
  anglaise en ligne (en/...) au lieu de la page française : textes, FAQ et titres viennent du site anglais actuel ;
- ce que le générateur écrit lui-même (intitulés, boutons) est traduit par le même dictionnaire ;
- les liens vont vers la page anglaise quand elle existe, sinon vers la page française (comme le site anglais actuel).
`check()` liste les textes restés en français, pour compléter le dictionnaire.
"""
import builtins
import contextlib
import html as H
import os
import re

from v2_en_dict import T, LINKS, CASES, JS
from v2_sectors import OUT, ROOT, Shell, head_seo, strip_seo

TN = {re.sub(r'\s+', ' ', k).strip(): v for k, v in T.items()}
INV = {v: k for k, v in LINKS.items()}

# page française lue par le générateur → page anglaise à lire à la place
SRC = {
    'tarifs': 'en/pricing', 'realisations': 'en/work', 'a-propos': 'en/about', 'outils': 'en/tools',
    'contact': 'en/contact', 'reserver-un-appel': 'en/book-a-call', 'affiliation': 'en/referral-program',
}
for _c in CASES:
    SRC[f'realisations/{_c}'] = f'en/work/{_c}'
LEGAL = {'terms/mentions.html': 'en/legal/legal-notice.html',
         'terms/politique-confidentialite.html': 'en/legal/privacy-policy.html',
         'terms/cgv.html': 'en/legal/terms-of-sale.html'}

PAGES = ['en', 'en/pricing', 'en/work', 'en/about', 'en/tools', 'en/contact', 'en/book-a-call',
         'en/referral-program', 'en/landing-page-design', 'en/munich'] + [f'en/work/{c}' for c in CASES] + list(LEGAL.values())


@contextlib.contextmanager
def english_sources():
    """Pendant la génération anglaise, les lectures de pages françaises lisent la page anglaise."""
    real = builtins.open
    redirect = {os.path.join(ROOT, fr, 'index.html'): os.path.join(ROOT, en, 'index.html') for fr, en in SRC.items()}
    redirect.update({os.path.join(ROOT, fr): os.path.join(ROOT, en) for fr, en in LEGAL.items()})

    def op(file, *a, **k):
        if isinstance(file, str) and file in redirect and os.path.exists(redirect[file]):
            file = redirect[file]
        return real(file, *a, **k)
    builtins.open = op
    try:
        yield
    finally:
        builtins.open = real


# ------------------------------------------------------------------ traduction d'une page
def _tr_text(t):
    key = re.sub(r'\s+', ' ', H.unescape(t)).strip()
    if not key:
        return t
    if key in TN:
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        return lead + H.escape(TN[key], quote=False) + trail
    return t


def translate(html):
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', html, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2:
            if p.startswith('<script') and 'ld+json' not in p[:80]:
                for fr, en in JS.items():
                    p = p.replace(fr, en)
            out.append(p)
            continue
        p = re.sub(r'>([^<>]+)<', lambda m: '>' + _tr_text(m.group(1)) + '<', p)
        p = re.sub(r'\b(alt|aria-label|title|placeholder)="([^"]*)"',
                   lambda m: f'{m.group(1)}="{H.escape(TN.get(re.sub(chr(92) + "s+", " ", H.unescape(m.group(2))).strip(), H.unescape(m.group(2))))}"', p)
        # prix et pourcentages à l'anglaise
        p = re.sub(r'(\d)[ \u00a0\u202f](\d{3})[ \u00a0\u202f]?€', r'€\1,\2', p)
        p = re.sub(r'(\d)[ \u00a0\u202f]%', r'\1%', p)
        out.append(p)
    html = ''.join(out)
    html = re.sub(r'<html lang="fr"', '<html lang="en"', html, count=1)
    return html.replace('/assets/video/film-msd-media-2027-', '/assets/video/film-msd-media-2027-en-').replace(
        '/assets/video/film-msd-media-2027-en-en-', '/assets/video/film-msd-media-2027-en-')


def _norm_path(u):
    if u.startswith('https://msd-media.com'):
        u = u[len('https://msd-media.com'):] or '/'
    if u.startswith('/lab/home-v2/'):
        u = '/' + u[len('/lab/home-v2/'):]
    elif u.startswith('/lab/v2/'):
        u = u[len('/lab/v2'):]
    return u


def en_links(html):
    """Liens vers la version anglaise d'une page quand elle existe."""
    def sub(m):
        u = m.group(2)
        if not (u.startswith('/') or u.startswith('https://msd-media.com')) or u.startswith('/assets'):
            return m.group(0)
        p = _norm_path(u)
        path, frag = (p.split('#', 1) + [''])[:2]
        if path in LINKS:
            return f'{m.group(1)}="{LINKS[path]}{"#" + frag if frag else ""}"'
        return m.group(0)
    # les balises <link> (canonical, versions de langue) gardent les adresses du site en ligne
    parts = re.split(r'(<link\b[^>]*>)', html)
    return ''.join(x if i % 2 else re.sub(r'\b(href)="([^"]*)"', sub, x) for i, x in enumerate(parts))


UK = None


def lang_switch(html, fr_url, en_url, lang):
    """Sélecteur de langue : langue courante et lien vers la même page dans l'autre langue."""
    global UK
    m = re.search(r'<div class="lang" data-lang>.*?</ul>\s*</div>', html, re.S)
    if not m:
        return html
    blk = m.group(0)
    fr_flag = re.search(r'<svg class="flag" viewBox="0 0 3 2".*?</svg>', blk, re.S).group(0)
    uk = re.search(r'<svg class="flag" viewBox="0 0 60 30".*?</svg>', blk, re.S)
    if uk:
        UK = uk.group(0)
    btn_flag, btn_lab = (UK, 'EN') if lang == 'en' else (fr_flag, 'FR')
    aria = 'Choose language' if lang == 'en' else 'Choisir la langue'
    new = (f'<div class="lang" data-lang>\n        <button class="lang__btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="{aria}">{btn_flag}{btn_lab}</button>\n'
           f'        <ul class="lang__menu" hidden>\n'
           f'          <li><a href="{fr_url}" hreflang="fr" lang="fr"{" aria-current=\"true\"" if lang == "fr" else ""}>{fr_flag}FR</a></li>\n'
           f'          <li><a href="{en_url}" hreflang="en" lang="en"{" aria-current=\"true\"" if lang == "en" else ""}>{UK}EN</a></li>\n'
           f'        </ul>\n      </div>')
    html = html[:m.start()] + new + html[m.end():]
    return mobile_switch(html, fr_url, en_url, lang, fr_flag)


def mobile_switch(html, fr_url, en_url, lang, fr_flag=None):
    """Menu mobile : un seul lien, vers la même page dans l'autre langue."""
    m = re.search(r'(<div class="menu__extra">)<a href="[^"]*" hreflang="[a-z]+" lang="[a-z]+">(.*?)</a>', html, re.S)
    if not m:
        return html
    if lang == 'fr':
        inner = m.group(2)
        link = f'<a href="{en_url}" hreflang="en" lang="en">{inner}</a>'
    else:
        flag = fr_flag or re.search(r'<svg class="flag" viewBox="0 0 3 2".*?</svg>', html, re.S).group(0)
        link = f'<a href="{fr_url}" hreflang="fr" lang="fr">{flag}FR</a>'
    return html[:m.start()] + m.group(1) + link + html[m.end():]


def fr_of(slug):
    """Page française équivalente d'une page anglaise (slug 'en/pricing' → '/tarifs/')."""
    path = '/' + slug + ('/' if not slug.endswith('.html') else '')
    if slug == 'en':
        path = '/en/'
    return INV.get(path, '/')


def en_of(fr_slug):
    """Page anglaise équivalente d'une page française (slug 'tarifs' → '/en/pricing/'), sinon l'accueil anglais."""
    path = '/' if fr_slug in ('', 'home') else '/' + fr_slug + ('/' if not fr_slug.endswith('.html') else '')
    return LINKS.get(path, '/en/')


# ------------------------------------------------------------------ coquille anglaise
def english_home(home_html):
    """Accueil V2 traduit, avec les balises SEO de l'accueil anglais en ligne (en/index.html)."""
    live = open(os.path.join(ROOT, 'en', 'index.html'), encoding='utf-8').read()
    seo = head_seo(live[live.index('<head>'):live.index('</head>')])
    h0, h1 = home_html.index('<head>') + len('<head>'), home_html.index('</head>')
    head = strip_seo(home_html[h0:h1])
    head = re.sub(r'<meta name="robots"[^>]*>\s*', '', head)
    html = home_html[:h0] + '\n<meta name="robots" content="noindex, nofollow">\n' + seo + '\n' + head + home_html[h1:]
    html = translate(en_links(html))
    return lang_switch(html, '/', '/en/', 'en')


class EnShell(Shell):
    """Comme Shell, mais sur l'accueil traduit ; chaque page est traduite et ses liens passent en anglais."""

    def __init__(self, extra_css=''):
        super().__init__(extra_css)
        en = english_home(self.home)
        # mêmes repères que Shell, recalculés sur l'accueil anglais
        self.home = en
        self.h0, self.h1 = en.index('<head>') + len('<head>'), en.index('</head>')
        m0 = en.index('<main')
        self.m0e = en.index('>', m0) + 1
        self.m1 = en.index('</main>')
        self.main = en[self.m0e:self.m1]
        base_head = strip_seo(en[self.h0:self.h1])
        base_head = re.sub(r'<meta name="robots"[^>]*>\s*', '', base_head)
        from v2_sectors import EXTRA_CSS
        self.base_head = base_head.replace('</style>', EXTRA_CSS + extra_css + '</style>', 1)

    def write(self, slug, main, rewrite_links):
        live_path = os.path.join(ROOT, slug) if slug.endswith('.html') else os.path.join(ROOT, slug, 'index.html')
        live = open(live_path, encoding='utf-8').read()
        seo = head_seo(live[live.index('<head>'):live.index('</head>')])
        head = '<head>\n<meta name="robots" content="noindex, nofollow">\n' + seo + '\n' + self.base_head
        home = self.home
        page = home[:home.index('<head>')] + head + home[self.h1:self.m0e] + '\n  ' + main + '\n' + home[self.m1:]
        page = translate(en_links(page))
        page = lang_switch(page, fr_of(slug), '/' + slug + ('/' if not slug.endswith('.html') else ''), 'en')
        page = rewrite_links(page, os.path.dirname(slug) if slug.endswith('.html') else slug)
        dst = os.path.join(OUT, slug) if slug.endswith('.html') else os.path.join(OUT, slug, 'index.html')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(page)


# ------------------------------------------------------------------ construction
def build(rewrite_links):
    import v2_pages as P
    import v2_util as U
    import v2_cases as C
    import v2_legal as Lg
    done, fails = [], []
    # accueil
    home = open(os.path.join(ROOT, 'lab', 'home-v2', 'index.html'), encoding='utf-8').read()
    page = english_home(home)
    page = rewrite_links(page, 'en')
    os.makedirs(os.path.join(OUT, 'en'), exist_ok=True)
    open(os.path.join(OUT, 'en', 'index.html'), 'w', encoding='utf-8').write(page)
    done.append('en')
    with english_sources():
        sh = EnShell(P.EXTRA_CSS)
        jobs = {
            'en/pricing': lambda: P.p_tarifs(sh),
            'en/work': lambda: P.p_realisations(sh),
            'en/about': lambda: P.p_apropos(sh),
            'en/tools': lambda: P.p_outils(sh),
            'en/contact': lambda: U.p_contact(sh, 'contact', 'en'),
            'en/book-a-call': lambda: U.p_booking(sh, 'reserver-un-appel', 'en'),
        }
        if hasattr(U, 'p_affiliation'):
            jobs['en/referral-program'] = lambda: U.p_affiliation(sh, 'affiliation', 'en')
        C.CARDS = C.cards_index()
        for i, c in enumerate(CASES):
            jobs[f'en/work/{c}'] = (lambda c=c, i=i: C.p_case(sh, c, i))
        for fr, en in LEGAL.items():
            jobs[en] = (lambda fr=fr: Lg.p_legal(fr))
        for slug, parts in offer_pages(sh).items():
            jobs[slug] = (lambda parts=parts: parts)
        for slug, fn in jobs.items():
            try:
                parts = fn()
            except Exception as e:
                fails.append(f'{slug}: {e!r}'[:220])
                continue
            sh.write(slug, '\n\n  '.join(p for p in parts if p), rewrite_links)
            done.append(slug)
    for f in fails:
        print('  page anglaise non convertie :', f)
    return done


# ------------------------------------------------------------------ pages d'offre anglaises
def landing_data():
    """Données de en/landing-page-design : structure de creation-landing-page (data/services.json),
    textes repris de la page anglaise en ligne (titre, sous-titre, sections, FAQ)."""
    import copy, json
    fr = json.load(open(os.path.join(ROOT, 'data', 'services.json'), encoding='utf-8'))['creation-landing-page']
    d = copy.deepcopy(fr)
    live = open(os.path.join(ROOT, 'en', 'landing-page-design', 'index.html'), encoding='utf-8').read()
    h1 = H.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', live, re.S).group(1))).strip()
    hero = live[live.index('<h1'):live.index('</section>', live.index('<h1'))]
    sub = re.search(r'</h1>\s*<p[^>]*>(.*?)</p>', hero, re.S).group(1).strip()
    d.update(lang='en', h1=h1, h1_lines=[h1], subtitle=sub)
    st = live[live.index('id="secteur"'):]
    st = st[:st.index('</section>')]
    rows = re.findall(r'<div class="story__text">(.*?)</div>\s*<div class="story__img"><img[^>]*alt="([^"]*)"', st, re.S)
    assert len(rows) == len(d['story']), 'sections de en/landing-page-design'
    for item, (txt, alt) in zip(d['story'], rows):
        item['title'] = H.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>(.*?)</h2>', txt, re.S).group(1))).strip()
        item['paragraphs'] = [p.strip() for p in re.findall(r'<p>(.*?)</p>', txt, re.S)]
        item['alt'] = H.unescape(alt)
    fq = live[live.index('id="faq"'):]
    fq = fq[:fq.index('</section>')]
    d['faq_title'] = H.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>(.*?)</h2>', fq, re.S).group(1))).strip()
    d['faq'] = [{'q': H.unescape(q).strip(), 'a': a.strip()}
                for q, a in re.findall(r'<summary>(.*?)</summary>(.*?)</details>', fq, re.S)]
    return d


def offer_pages(sh):
    """en/munich (data/services.json) et en/landing-page-design, sur le modèle des pages d'offre V2."""
    import json
    import v2_sectors as S
    from v2_film import film_section
    data = {'en/munich': json.load(open(os.path.join(ROOT, 'data', 'services.json'), encoding='utf-8'))['en/munich'],
            'en/landing-page-design': landing_data()}
    chiffres, comparatif = sh.sec(sid='chiffres'), sh.sec(sid='comparatif')
    tail = '\n\n  '.join(sh.sec(sid=x) for x in ('process', 'tarifs', 'avis'))
    out = {}
    for slug, d in data.items():
        if 'focus' in d:
            parts = [S.hero(d, sh.main, slug), S.city_intro(d, slug), chiffres, S.city_focus(d), S.card_groups(d)]
        else:
            parts = [S.hero(d, sh.main, slug), S.stories(d), chiffres, S.card_groups(d)]
        has_imgs = any(c.get('img') for g in d.get('cards', []) for c in g.get('cards', []))
        if not has_imgs:
            parts.append(sh.sec(sid='realisations'))
        parts += [film_section(lang='en'), comparatif, sh.sec(cls='mq'), tail, S.faq(d), sh.sec(sid='contact')]
        out[slug] = parts
    return out


def fr_switches(rewrite_links):
    """Pages françaises de lab/v2 : le bouton EN mène à la page anglaise équivalente quand elle existe."""
    n = 0
    for dirpath, _, files in os.walk(OUT):
        rel = os.path.relpath(dirpath, OUT)
        if rel == 'en' or rel.startswith('en' + os.sep) or 'index.html' not in files:
            continue
        slug = '' if rel == '.' else rel.replace(os.sep, '/')
        en = en_of(slug)
        if en == '/en/':
            continue
        f = os.path.join(dirpath, 'index.html')
        s = open(f, encoding='utf-8').read()
        m = re.search(r'<div class="lang" data-lang>.*?</ul>\s*</div>', s, re.S)
        if not m:
            continue
        blk = lang_switch(m.group(0), '/' + slug + '/', en, 'fr')
        s = s[:m.start()] + rewrite_links(blk, slug) + s[m.end():]
        mm = re.search(r'<div class="menu__extra"><a [^>]*>.*?</a>', s, re.S)
        if mm:
            s = s[:mm.start()] + rewrite_links(mobile_switch(mm.group(0), '/' + slug + '/', en, 'fr'), slug) + s[mm.end():]
        open(f, 'w', encoding='utf-8').write(s)
        n += 1
    return n


FRENCH = re.compile(r"(?i)(?:\b(?:le|la|les|des|du|une|votre|vos|nous|pour|avec|sans|sur|dans|est|sont|aux|chez|été|très|déjà|ou|où|à)\b|[éèêàùçôîû])")


def check(slugs):
    """Textes visibles restés en français dans les pages anglaises générées."""
    out = {}
    for slug in slugs:
        f = os.path.join(OUT, slug) if slug.endswith('.html') else os.path.join(OUT, slug, 'index.html')
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        b = s[s.index('<body'):]
        b = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>', '', b, flags=re.S)
        left = []
        for t in re.findall(r'>([^<>]+)<', b):
            t = re.sub(r'\s+', ' ', H.unescape(t)).strip()
            if len(t) > 2 and FRENCH.search(t) and not re.fullmatch(r"[A-ZÀ-Ü][\wÀ-ÿ'’ .&-]*", t):
                left.append(t)
        for a in re.findall(r'\b(?:alt|aria-label|placeholder)="([^"]+)"', b):
            a = H.unescape(a)
            if FRENCH.search(a):
                left.append('@' + a)
        out[slug] = list(dict.fromkeys(left))
    return out
