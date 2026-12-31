"""Mise en ligne de la V2 : copie des pages générées (lab/v2, lab/home-v2) à la racine du site.

Utilisé par lab/go-live.py (bascule du 2027-01-01) et par lab/v2-blog.py (blog après la bascule).

Pour chaque page publiée :
- chemins /lab/... remplacés par les chemins du site (/, /assets/img/v2/, /assets/img/v2-art/) ;
- balise robots de test (noindex) retirée ; la balise robots de l'ancienne page est gardée si elle en avait une ;
- suivi des visites de la V1 ajouté (GA4, Clarity, suivi MSD, bandeau cookies, assets/js/script.min.js) ;
- liens vers MSD Care (page supprimée) remplacés par les tarifs.
"""
import html as H
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB = os.path.join(ROOT, 'lab')
OUT = os.path.join(LAB, 'v2')

TEST_ROBOTS = '<meta name="robots" content="noindex, nofollow">'
MARK = '<!-- msd-v2 -->'

BANNER_CSS = """<style>
.cookie-consent { position: fixed; left: 16px; bottom: 16px; z-index: 9999; width: min(400px, calc(100vw - 32px)); background: #232323; color: #fff; border: 1px solid #232323; padding: 20px; font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Arial, sans-serif; }
.cookie-consent[hidden] { display: none; }
.cookie-consent__text { margin: 0 0 16px; font-size: 14px; line-height: 20px; color: #fff; }
.cookie-consent__text a { color: #fff; text-decoration: underline; text-underline-offset: 3px; }
.cookie-consent__actions { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.cookie-consent__btn { font: inherit; font-size: 14px; font-weight: 500; height: 40px; border: 1px solid #fff; background: transparent; color: #fff; cursor: pointer; }
.cookie-consent__btn:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
.cookie-consent__btn--accept { background: #fff; color: #232323; }
.cookie-consent__btn:hover { opacity: .85; }
body:has(.menu.is-open) .cookie-consent { display: none; } /* ne recouvre pas le menu ouvert */
@media (max-width: 767px) { /* téléphone : en bas, plus compact */
  .cookie-consent { padding: 12px; box-shadow: 0 0 0 4px #efefef; } /* bordure claire : ne se confond pas avec les boutons noirs dessous */
  .cookie-consent__text { margin-bottom: 10px; font-size: 13px; line-height: 18px; }
  .cookie-consent__btn { height: 38px; }
}
</style>"""

BANNER_EN = """<div class="cookie-consent" id="cookie-consent" role="dialog" aria-label="Cookie consent" hidden>
    <div class="cookie-consent__inner">
      <p class="cookie-consent__text" data-i18n="cookie_text">We use cookies to measure site traffic and improve your experience. <a href="https://msd-media.com/en/legal/privacy-policy.html" target="_blank" rel="noopener noreferrer">Learn more</a></p>
      <div class="cookie-consent__actions">
        <button type="button" class="cookie-consent__btn cookie-consent__btn--refuse" id="cookie-refuse" data-i18n="cookie_refuse">Decline</button>
        <button type="button" class="cookie-consent__btn cookie-consent__btn--accept" id="cookie-accept" data-i18n="cookie_accept">Accept</button>
      </div>
    </div>
  </div>"""

SCRIPT = '<script src="/assets/js/script.min.js" defer></script>'


def _read(p):
    return open(p, encoding='utf-8').read()


def tracking_head():
    return _read(os.path.join(LAB, 'v2-tracking-head.html')).strip()


def banner(lang):
    return BANNER_EN if lang == 'en' else _read(os.path.join(LAB, 'v2-tracking-banner.html')).strip()


def old_robots(root, dst_rel):
    """Balise robots de la page qui se trouve déjà à cet endroit (ancienne page ou page déjà publiée), ou ''."""
    p = os.path.join(root, dst_rel)
    if not os.path.exists(p):
        return ''
    m = re.search(r'<meta name="robots"[^>]*>', _read(p))
    return m.group(0) if m else ''


def fix_paths(html):
    html = re.sub(r'/lab/home-v2/(?=[\w./-]+\.(?:png|webp|jpe?g|svg|gif|mp4)\b)', '/assets/img/v2/', html)
    html = html.replace('/lab/home-v2/', '/')
    html = html.replace('/lab/v2-art/', '/assets/img/v2-art/')
    html = html.replace('/lab/v2/', '/')
    html = html.replace('href="/tarifs/msd-care/"', 'href="/tarifs/"')
    html = html.replace('href="/en/pricing/msd-care/"', 'href="/en/pricing/"')
    html = html.replace('href="https://msd-media.com/tarifs/msd-care/"', 'href="https://msd-media.com/tarifs/"')
    return html


def _text(fragment):
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', fragment, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', H.unescape(t)).strip()


def _squash(t):
    return re.sub(r'\s+', '', t)


def fix_faq_schema(html):
    """Données FAQPage alignées sur la FAQ visible de la page V2 (Google demande des réponses visibles)."""
    body = html[html.find('<body'):]
    visible = _squash(_text(body))
    pairs = [(_text(q), _text(a)) for q, a in
             re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', body, re.S)]

    def fix_node(node):
        if not isinstance(node, dict) or node.get('@type') != 'FAQPage':
            return node
        ents = node.get('mainEntity', [])
        ok = [e for e in ents if _squash(H.unescape(e.get('acceptedAnswer', {}).get('text', ''))) in visible]
        if len(ok) == len(ents) and ents:
            return node
        if len(pairs) >= 3:
            node['mainEntity'] = [{'@type': 'Question', 'name': q,
                                   'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
            return node
        if ok:
            node['mainEntity'] = ok
            return node
        return None

    def sub(m):
        try:
            data = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        if isinstance(data, dict) and '@graph' in data:
            g = [fix_node(n) for n in data['@graph']]
            data['@graph'] = [n for n in g if n is not None]
            new = data
        elif isinstance(data, list):
            new = [n for n in (fix_node(x) for x in data) if n is not None]
        else:
            new = fix_node(data)
        if new is None or new == []:
            return ''
        if new == json.loads(m.group(2)):
            return m.group(0)
        return m.group(1) + json.dumps(new, ensure_ascii=False) + m.group(3)

    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', sub, html, flags=re.S)


def add_canonical(html, dst_rel):
    if 'rel="canonical"' in html:
        return html
    path = dst_rel[:-len('index.html')] if dst_rel.endswith('index.html') else dst_rel
    return html.replace('</title>', '</title>\n<link rel="canonical" href="https://msd-media.com/' + path + '">', 1)


def fix_dead_anchors(html, rel):
    """Boutons repris de l'accueil (#contact, #realisations) sur une page sans ces sections : ils mènent à la vraie page."""
    en = rel.startswith('en/')
    for a, to in (('contact', '/en/book-a-call/' if en else '/reserver-un-appel/'),
                  ('realisations', '/en/work/' if en else '/realisations/')):
        if f'id="{a}"' not in html:
            html = html.replace(f'href="#{a}"', f'href="{to}"')
    return html


def process(html, dst_rel, robots):
    """Page V2 générée -> page prête pour la racine du site."""
    lang = 'en' if dst_rel.startswith('en/') else 'fr'
    html = fix_paths(html)
    html = fix_faq_schema(html)
    if 'http-equiv="content-language"' not in html:
        tag = '<meta http-equiv="content-language" content="%s" />' % ('en' if lang == 'en' else 'fr-FR')
        html = re.sub(r'(<meta charset="[^"]*"\s*/?>)', lambda m: m.group(1) + '\n  ' + tag, html, count=1)
    if dst_rel.endswith('index.html') and dst_rel != '404/index.html':
        html = add_canonical(html, dst_rel)
    html = html.replace(TEST_ROBOTS + '\n', '').replace(TEST_ROBOTS, '')
    html = re.sub(r'<meta name="robots"[^>]*>\s*', '', html)
    head_add = MARK + '\n'
    if robots:
        head_add += robots + '\n'
    if 'AI referrer detection' not in html:
        head_add += tracking_head() + '\n'
    if '.cookie-consent {' not in html:
        head_add += BANNER_CSS + '\n'
    html = html.replace('</head>', head_add + '</head>', 1)
    body_add = ''
    if 'id="cookie-consent"' not in html:
        body_add += banner(lang) + '\n'
    if 'script.min.js' not in html:
        body_add += SCRIPT + '\n'
    if body_add:
        i = html.rindex('</body>')
        html = html[:i] + body_add + html[i:]
    return fix_dead_anchors(html, dst_rel)


def skip(rel):
    parts = rel.split('/')
    if any(p.startswith('_') or p.endswith('-piste1') for p in parts):
        return True
    if rel in ('v2-base.css', 'v2-skin.css') or rel.startswith('css/'):
        return True
    return False


def generated_files(prefix=''):
    """Fichiers de lab/v2 à publier (chemins relatifs), éventuellement limités à un dossier."""
    out = []
    for d, dirs, files in os.walk(os.path.join(OUT, prefix)):
        for f in files:
            rel = os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, '/')
            if not skip(rel):
                out.append(rel)
    return sorted(out)


def copy_assets(root, html_texts):
    """Copie les images de lab/home-v2 et de lab/v2-art citées par les pages."""
    n = 0
    home = os.path.join(LAB, 'home-v2')
    for d, dirs, files in os.walk(home):
        for f in files:
            if f == 'index.html':
                continue
            rel = os.path.relpath(os.path.join(d, f), home)
            dst = os.path.join(root, 'assets', 'img', 'v2', rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(d, f), dst)
            n += 1
    refs = set()
    for t in html_texts:
        refs |= set(re.findall(r'/lab/v2-art/([\w./-]+\.(?:png|webp|jpe?g|svg|gif))', t))
    for rel in refs:
        src = os.path.join(LAB, 'v2-art', rel)
        if os.path.exists(src):
            dst = os.path.join(root, 'assets', 'img', 'v2-art', rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            n += 1
    return n


def publish(root=ROOT, prefix='', home=True):
    """Copie les pages générées à la racine. Renvoie la liste des chemins écrits."""
    jobs = []
    for rel in generated_files(prefix):
        jobs.append((os.path.join(OUT, rel), rel))
    if home:
        jobs.append((os.path.join(LAB, 'home-v2', 'index.html'), 'index.html'))
        if os.path.exists(os.path.join(OUT, '404', 'index.html')):
            jobs.append((os.path.join(OUT, '404', 'index.html'), '404.html'))
    texts = []
    written = []
    for src, rel in jobs:
        dst = os.path.join(root, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if rel.endswith('.html'):
            raw = _read(src)
            texts.append(raw)
            robots = old_robots(root, rel)
            if rel in ('404.html', '404/index.html') and not robots:
                robots = '<meta name="robots" content="noindex, follow" />'
            open(dst, 'w', encoding='utf-8').write(process(raw, rel, robots))
        else:
            shutil.copy2(src, dst)
        written.append(rel)
    copy_assets(root, texts)
    return written


def leftovers(root, rels):
    """Pages publiées qui citent encore /lab/ ou gardent la balise de test."""
    bad = []
    for rel in rels:
        if not rel.endswith('.html'):
            continue
        t = _read(os.path.join(root, rel))
        if '/lab/' in t or TEST_ROBOTS in t:
            bad.append(rel)
    return bad
