#!/usr/bin/env python3
"""Construit, en local, les pages du menu dans le nouveau design (V2 noir et blanc).

Pour chaque page source (FR, en ligne aujourd'hui), le script :
- remplace l'ancien en-tête et l'ancien pied de page par ceux de la page d'accueil V2 (lab/home-v2) ;
- garde le contenu de la page (<main>) et ses feuilles de style ;
- ajoute v2-base.css (en-tête, menu, pied de page, boutons, extraits de l'accueil V2)
  et v2-skin.css (passe les blocs existants au noir et blanc, angles droits, police système) ;
- réécrit les liens pour que la navigation reste dans les pages V2 locales.

Sortie : lab/v2/<chemin>/index.html (dossier ignoré par git, pages en noindex).
Lancer depuis la racine du dépôt : python3 lab/v2-build.py
"""
import json
import glob
import html as H
import os
import re
import shutil
import posixpath

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB = os.path.join(ROOT, 'lab')
HOME = os.path.join(LAB, 'home-v2', 'index.html')
OUT = os.path.join(LAB, 'v2')

PAGES = [
    'tarifs', 'realisations',
    'creation-landing-page', 'creation-site-web', 'refonte-site-web', 'seo-local', 'audit-seo',
    'creation-site-web-annecy', 'refonte-site-web-annecy',
    'seo-local-annecy', 'audit-seo-annecy',
    'agence-web-annecy', 'landing-page-annecy', 'agence-web-chambery', 'agence-web-geneve', 'agence-web-munich',
    'agence-web-strasbourg', 'creation-site-web-strasbourg', 'refonte-site-web-strasbourg', 'seo-local-strasbourg',
    'audit-seo-strasbourg', 'landing-page-strasbourg',
    'site-web-avocat', 'site-web-medecin', 'site-web-medecine-esthetique', 'site-web-dentiste',
    'site-web-dermatologue', 'site-web-psychologue', 'site-web-chirurgie-esthetique',
    'site-web-centre-laser', 'site-web-immobilier', 'site-web-restaurant', 'site-web-artisan',
    'site-web-architecte', 'site-web-coach',
    'blog', 'glossaire', 'outils', 'a-propos', 'devis',
    'reserver-un-appel', 'contact', 'confirmation-reservation-appel', 'confirmation-contact', 'plan-du-site', '404', 'affiliation',
    'outils/audit-site', 'outils/chatgpt-peut-il-lire-mon-site', 'outils/apercu-google', 'outils/generateur-llms-txt',
    'presse', 'recrutement', 'faq-seo', 'template-landing-page', 'configurateur', 'kit/sedestral-4c8e1b',
]
PAGESET = set(PAGES)
# articles du blog reconstruits au modèle V2 (aperçu)
import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_pages as _v2p
PAGESET |= {'blog/articles/' + a for a in _v2p.ARTICLES}
import v2_cases as _v2c
PAGESET |= {'realisations/' + c for c in _v2c.CASES}
import v2_legal as _v2l
PAGESET |= set(_v2l.LEGAL)
import v2_en as _v2e
PAGESET |= set(_v2e.PAGES)

# ---------------------------------------------------------------- CSS de base
BASE_PREFIXES = (
    ':root', '*', 'html', 'button, input', 'b, strong', 'body', 'img', 'a', 'h1, h2, h3, h4, p',
)
BASE_CLASSES = (
    'wrap', 'film', 'h1', 'h2', 'h3', 't16', 't17', 't14', 't13', 'mono', 'muted', 'btn', 'eyebrow',
    'banner', 'header', 'nav-item', 'mega', 'flag', 'lang', 'wa', 'menu', 'footer', 'mbar',
    'social', 'partners', 'partner', 'cities', 'sorank', 'fcol', 'rank', 'is-invert', 'is-lfdn', 'is-sortlist',
)


def split_rules(css):
    """Découpe une feuille en règles de premier niveau (gère les @media à un niveau)."""
    rules, i, n = [], 0, len(css)
    while i < n:
        if css.startswith('/*', i):
            j = css.find('*/', i) + 2
            i = j
            continue
        if css[i].isspace():
            i += 1
            continue
        j = css.find('{', i)
        if j < 0:
            break
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < n:
            if css.startswith('/*', k):
                k = css.find('*/', k) + 2
                continue
            if css[k] == '{':
                depth += 1
            elif css[k] == '}':
                depth -= 1
            k += 1
        rules.append((head, css[j + 1:k - 1]))
        i = k
    return rules


def keep_selector(sel):
    sel = sel.strip()
    if sel.startswith(BASE_PREFIXES):
        return True
    classes = re.findall(r'\.([a-zA-Z][\w-]*)', sel)
    if not classes:
        return False
    for c in classes:
        root = c.split('__')[0].split('--')[0]
        if root in BASE_CLASSES:
            continue
        return False
    return True


def base_css(home_css):
    out = []
    for head, body in split_rules(home_css):
        if head.startswith('@media') or head.startswith('@supports'):
            inner = [f'  {h} {{{b}}}' for h, b in split_rules(body) if all(keep_selector(s) for s in h.split(','))]
            if inner:
                out.append(head + ' {\n' + '\n'.join(inner) + '\n}')
        elif head.startswith('@keyframes'):
            continue
        elif all(keep_selector(s) for s in head.split(',')):
            out.append(f'{head} {{{body}}}')
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- liens

def map_url(url, src_dir):
    """src_dir : dossier de la page source (ex. 'tarifs/msd-care')."""
    if not url or url.startswith(('#', 'mailto:', 'tel:', 'data:', 'javascript:', 'http://', '//')):
        return url
    if url.startswith('https://msd-media.com'):
        path = url[len('https://msd-media.com'):] or '/'
    elif url.startswith('https://'):
        return url
    elif url.startswith('/'):
        path = url
    else:
        path = posixpath.normpath(posixpath.join('/' + src_dir + '/', url))
        if url.endswith('/') and not path.endswith('/'):
            path += '/'
    frag = ''
    if '#' in path:
        path, frag = path.split('#', 1)
        frag = '#' + frag
    query = ''
    if '?' in path:
        path, query = path.split('?', 1)
        query = '?' + query
    key = path.strip('/')
    if key == '' and not url.startswith(('/assets', '../assets')):
        return '/lab/home-v2/' + query + frag
    if key in PAGESET and key.endswith('.html'):
        return '/lab/v2/' + key + query + frag
    if key in PAGESET:
        return '/lab/v2/' + key + '/' + query + frag
    return path + query + frag


def rewrite_links(html, src_dir):
    # les adresses officielles (canonical, versions de langue) restent celles du site en ligne
    keep = []
    def protect(m):
        keep.append(m.group(0))
        return f'\x00KEEP{len(keep) - 1}\x00'
    html = re.sub(r'<link[^>]*\brel="(?:canonical|alternate)"[^>]*>', protect, html)
    html = _rewrite_links(html, src_dir)
    return re.sub(r'\x00KEEP(\d+)\x00', lambda m: keep[int(m.group(1))], html)


def _rewrite_links(html, src_dir):
    def attr(m):
        return f'{m.group(1)}="{map_url(m.group(2), src_dir)}"'
    html = re.sub(r'\b(href|src|poster|data-src|action)="([^"]*)"', attr, html)

    def srcset(m):
        parts = []
        for p in m.group(2).split(','):
            p = p.strip()
            if not p:
                continue
            bits = p.split()
            bits[0] = map_url(bits[0], src_dir)
            parts.append(' '.join(bits))
        return f'{m.group(1)}="{", ".join(parts)}"'
    html = re.sub(r'\b(srcset|imagesrcset)="([^"]*)"', srcset, html)
    html = re.sub(r"url\((['\"]?)(\.\./)+assets/", r"url(\1/assets/", html)
    return html



# ---------------------------------------------------------------- couleurs

# couleurs de marques tierces gardées telles quelles (résultat Google, logos)
KEEP_COLORS = {'1a0dab', '4285f4', '1877f2', '0a66c2', '34a853', 'fbbc05', 'ea4335'}


def _mono_rgb(r, g, b):
    """Bleu de la V1 -> encre ou gris de même clarté ; autre couleur -> None (inchangée)."""
    if not (b > 140 and b - r > 50 and b - g > 20):
        return None
    lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
    if lum < 0.6:
        return (35, 35, 35)
    v = round(150 + (lum - 0.6) / 0.4 * 105)
    return (v, v, v)


def mono(text):
    """Retire le bleu de la V1 d'un texte CSS ou HTML."""
    def hx(m):
        h = m.group(1)
        full = ''.join(c * 2 for c in h) if len(h) == 3 else h[:6]
        if full.lower() in KEEP_COLORS:
            return m.group(0)
        r, g, b = (int(full[i:i + 2], 16) for i in (0, 2, 4))
        n = _mono_rgb(r, g, b)
        if not n:
            return m.group(0)
        alpha = h[6:] if len(h) == 8 else ''
        return '#%02x%02x%02x%s' % (*n, alpha)
    text = re.sub(r'#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z_-])', hx, text)

    def rg(m):
        r, g, b = int(m.group(2)), int(m.group(3)), int(m.group(4))
        n = _mono_rgb(r, g, b)
        if not n:
            return m.group(0)
        return f'{m.group(1)}({n[0]}, {n[1]}, {n[2]}{m.group(5)})'
    # filtres CSS qui recolorent une icône en bleu (étoiles des avis) -> encre
    text = re.sub(r'brightness\(0\)\s*saturate\(100%\)\s*invert\([^)]*\)\s*sepia\([^)]*\)\s*saturate\([^)]*\)\s*'
                  r'hue-rotate\((?:1[89]\d|2[0-6]\d)(?:\.\d+)?deg\)(?:\s*(?:brightness|contrast)\([^)]*\))*',
                  'brightness(0) invert(14%)', text)
    return re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*((?:,\s*[\d.]+%?)?)\)', rg, text)


def mono_stylesheets(html):
    """Remplace chaque feuille /assets/css/x.css par sa copie sans bleu /lab/v2/css/x.css."""
    def link(m):
        path = m.group(2)
        name = path.split('?')[0]
        if not name.startswith('/assets/css/'):
            return m.group(0)
        srcf = os.path.join(ROOT, name.lstrip('/'))
        if not os.path.exists(srcf):
            return m.group(0)
        dstname = name[len('/assets/css/'):]
        dst = os.path.join(OUT, 'css', dstname)
        if not os.path.exists(dst):
            css = open(srcf, encoding='utf-8').read()
            css = re.sub(r"url\((['\"]?)\.\./", r"url(\1/assets/", css)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, 'w', encoding='utf-8').write(mono(css))
        return f'{m.group(1)}"/lab/v2/css/{dstname}"'
    return re.sub(r'(<link[^>]*?\bhref=)"([^"]+\.css[^"]*)"', link, html)


# ---------------------------------------------------------------- assemblage


OG_OLD = 'https://msd-media.com/assets/img/img-cover.webp'
OG_NEW = {'fr': 'https://msd-media.com/assets/img/og-msd-media-2027.jpg',
          'en': 'https://msd-media.com/assets/img/og-msd-media-2027-en.jpg'}
OG_ALT = {'fr': 'MSD Media : sites web et landing pages sur mesure, livrés en 21 jours',
          'en': 'MSD Media: custom websites and landing pages, delivered in 21 days'}


def og_images():
    """Image de partage 2027 (sans prix) sur les pages V2 qui avaient l'image générique,
    et balises de partage complètes sur les pages sans équivalent en ligne."""
    n = 0
    for path in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
        s = open(path, encoding='utf-8').read()
        lang = 'en' if re.search(r'<html lang="en"', s) else 'fr'
        new = OG_NEW[lang]
        t = s.replace(OG_OLD, new)
        head = t[:t.index('</head>')]
        if 'og:image' not in head:
            title = H.unescape(re.search(r'<title>(.*?)</title>', head, re.S).group(1)).strip()
            m = re.search(r'<meta name="description" content="([^"]*)"', head)
            desc = H.unescape(m.group(1)) if m else ''
            m = re.search(r'<link rel="canonical" href="([^"]*)"', head)
            url = m.group(1) if m else ''
            e = lambda x: H.escape(x, quote=True)
            tags = [f'<meta property="og:type" content="website">', f'<meta property="og:title" content="{e(title)}">',
                    f'<meta property="og:description" content="{e(desc)}">'] + ([f'<meta property="og:url" content="{e(url)}">'] if url else []) + [
                    f'<meta property="og:image" content="{new}">', '<meta property="og:image:width" content="1200">',
                    '<meta property="og:image:height" content="630">', f'<meta property="og:image:alt" content="{e(OG_ALT[lang])}">',
                    '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:image" content="{new}">']
            t = t.replace('</head>', '\n'.join(tags) + '\n</head>', 1)
        t = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")',
                   lambda m: m.group(1) + H.escape(OG_ALT[lang], quote=True) + m.group(2), t) if new in t else t
        if t != s:
            open(path, 'w', encoding='utf-8').write(t)
            n += 1
    return n

def main():
    home = open(HOME, encoding='utf-8').read()
    home_css = re.search(r'<style[^>]*>(.*?)</style>', home, re.S).group(1)
    os.makedirs(OUT, exist_ok=True)
    shutil.rmtree(os.path.join(OUT, 'css'), ignore_errors=True)
    open(os.path.join(OUT, 'v2-base.css'), 'w', encoding='utf-8').write(
        '/* Généré par lab/v2-build.py à partir de lab/home-v2 : ne pas modifier à la main. */\n' + base_css(home_css))

    a = home.index('<div class="banner">')
    b = home.index('</header>') + len('</header>')
    m0 = home.index('<div class="menu" data-menu')
    m1 = home.index('<main') if '<main' in home else home.index('<section', m0)
    top = home[a:b] + '\n' + home[b:m1]
    # le menu se termine avant le premier contenu de l'accueil
    menu_end = home.index('</div>\n', home.index('<div class="menu__cta">')) + len('</div>\n')
    menu_close = home.index('</div>', menu_end) + len('</div>')
    top = home[a:b] + '\n' + home[m0:menu_close]
    f0 = home.index('<footer')
    f1 = home.index('</footer>') + len('</footer>')
    footer = home[f0:f1]
    mb0 = home.index('<div class="mbar"')
    mb1 = home.index('</div>', mb0) + len('</div>')
    mbar = home[mb0:mb1]

    # scripts de l'en-tête (menu, langue) et de la barre mobile
    scripts = re.findall(r'<script>(.*?)</script>', home, re.S)
    head_js = [s for s in scripts if "data-menu-open" in s or "[data-mbar]" in s]
    js = ''.join(f'<script>{s}</script>\n' for s in head_js)

    # pages secteur : construites sur le modèle de l'accueil V2 (lab/v2_sectors.py)
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import v2_sectors
    import v2_pages
    done = set(json.load(open(os.path.join(ROOT, 'data', 'sectors.json'), encoding='utf-8')))
    done |= set(json.load(open(os.path.join(ROOT, 'data', 'services.json'), encoding='utf-8'))) & PAGESET
    done |= set(json.load(open(os.path.join(ROOT, 'lab', 'v2-services-generiques.json'), encoding='utf-8'))) & PAGESET
    print(f'{v2_sectors.build(map_url, rewrite_links, pages=done)} pages secteur et offres écrites (modèle de l\'accueil)')
    built = v2_pages.build(rewrite_links)
    done |= built
    print(f'{len(built)} autres pages écrites sur le modèle de l\'accueil : {", ".join(sorted(built))}')
    print(f'{v2_pages.apply_page_art()} pages métier et ville avec leur propre illustration')
    print(f'{v2_pages.build_articles(rewrite_links)} article(s) du blog au modèle V2 (v2_pages.ARTICLES)')
    print(f'{_v2c.build_cases(rewrite_links)} étude(s) de cas au modèle V2 (lab/v2_cases.py)')
    print(f'{_v2l.build_legal(rewrite_links)} page(s) légale(s) au modèle V2 (lab/v2_legal.py)')
    print(f'{v2_pages.trim_faq()} FAQ ramenées à 10 questions (lab/v2-faq.json)')
    en_done = _v2e.build(rewrite_links)
    print(f'{len(en_done)} page(s) anglaise(s) au modèle V2 (lab/v2_en.py)')
    left = {k: v for k, v in _v2e.check(en_done).items() if v}
    for k, v in left.items():
        print(f'  {k} : {len(v)} texte(s) encore en français')
    print(f'{_v2e.fr_switches(rewrite_links)} page(s) française(s) dont le bouton EN mène à la page anglaise équivalente')
    print(f'{_v2p.v2_old.structure_images(OUT)} page(s) avec la maquette de landing page 2027')
    print(f'{og_images()} page(s) avec l’image de partage 2027 (assets/img/og-msd-media-2027*.jpg)')

    for page in PAGES:
        if page in done:
            continue
        src = os.path.join(ROOT, page, 'index.html')
        html = open(src, encoding='utf-8').read()
        # en-tête et pied de page
        h0 = html.index('<header class="nav"')
        h1 = html.index('</header>', h0) + len('</header>')
        html = html[:h0] + top + html[h1:]
        ft0 = html.index('<footer class="site-footer"')
        ft1 = html.index('</footer>', ft0) + len('</footer>')
        html = html[:ft0] + footer + '\n' + mbar + html[ft1:]
        # ancien bandeau d'annonce de la V1 (remplacé par le bandeau de la V2)
        html = re.sub(r'<div class="top-announcement"[^>]*>.*?</div>\s*', '', html, count=1, flags=re.S)
        # anciens scripts de navigation (remplacés par ceux de la V2)
        html = re.sub(r'<script src="[^"]*theme-v2\.min\.js[^"]*"[^>]*></script>\s*', '', html)
        html = re.sub(r'<script src="[^"]*chat-widget\.min\.js[^"]*"[^>]*></script>\s*', '', html)
        # robots : pages de test
        html = re.sub(r'<meta name="robots"[^>]*>', '', html)
        html = html.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
        html = rewrite_links(html, page)
        html = mono_stylesheets(mono(html))
        css = ('<link rel="stylesheet" href="/lab/v2/v2-base.css">\n'
               '<link rel="stylesheet" href="/lab/v2/v2-skin.css">\n')
        html = html.replace('</head>', css + '</head>', 1)
        html = html.replace('</body>', js + '</body>', 1)
        dst = os.path.join(OUT, page, 'index.html')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(html)
    print(f'{len([p for p in PAGES if p not in done])} pages restées sur l\'ancienne structure')


if __name__ == '__main__':
    main()
