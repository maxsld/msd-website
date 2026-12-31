"""Pages légales au modèle V2 (aperçu local) : mentions légales, CGV, politique de confidentialité.

Le texte vient tel quel des pages en ligne (terms/*.html). Seule la mise en forme change :
titre, sommaire à gauche, texte à droite, comme les articles du blog.
Le bloc « MSD Media en bref » (ai-door) n'est pas repris, comme sur les autres pages V2.
"""
import os
import re

from v2_sectors import OUT, ROOT, Shell, esc, head_seo
import v2_pages as P
from v2_cases import CASE_JS, slugify, text

LEGAL = ['terms/mentions.html', 'terms/cgv.html', 'terms/politique-confidentialite.html']
NAMES = {'terms/mentions.html': 'Mentions légales', 'terms/cgv.html': 'CGV',
         'terms/politique-confidentialite.html': 'Confidentialité'}

LEGAL_CSS = """<style>
/* ---- pages légales V2 ---- */
.lhero .h1 { max-width: 900px; }
.lhero__lead { margin: 20px 0 0; max-width: 640px; font-size: 18px; line-height: 28px; color: var(--muted); }
.lhero__nav { display: flex; flex-wrap: wrap; margin-top: 32px; border: 1px solid var(--divider); width: fit-content; max-width: 100%; }
.lhero__nav a { padding: 10px 18px; font-size: 14px; line-height: 20px; color: var(--fg); text-decoration: none; background: var(--card); border-left: 1px solid var(--divider); }
.lhero__nav a:first-child { border-left: 0; }
.lhero__nav a:hover { background: var(--bg); }
.lhero__nav a[aria-current="page"] { background: var(--fg); color: var(--card); }
.lprose h2:first-child { margin-top: 0; }
.ltoc summary { display: block; list-style: none; cursor: default; }
.ltoc summary::-webkit-details-marker { display: none; }
.lprose dl { display: grid; grid-template-columns: minmax(140px, 220px) minmax(0, 1fr); margin: 24px 0; border-top: 1px solid var(--divider); }
.lprose dt, .lprose dd { margin: 0; padding: 14px 0; border-bottom: 1px solid var(--divider); font-size: 16px; line-height: 24px; }
.lprose dt { color: var(--muted); padding-right: 20px; }
.lprose dd { color: var(--fg); font-weight: 500; overflow-wrap: anywhere; }
.lprose .note { padding: 16px 20px; background: var(--card); border-left: 3px solid var(--fg); font-size: 15px; line-height: 24px; }
.lprose .llinks { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 24px; }
@media (max-width: 900px) {
  .lhero__lead { font-size: 16px; line-height: 25px; }
  .lhero__nav { width: 100%; }
  .lhero__nav a { flex: 1 1 auto; text-align: center; padding: 10px 12px; }
  .lprose dl { grid-template-columns: minmax(0, 1fr); }
  .lprose dt { padding: 14px 0 0; border-bottom: 0; font-size: 14px; }
  .lprose dd { padding-top: 2px; }
  .ltoc { border: 1px solid var(--divider); background: var(--card); }
  .ltoc summary { display: flex; justify-content: space-between; align-items: center; padding: 14px 16px; cursor: pointer; font-size: 15px; color: var(--fg); }
  .ltoc summary::after { content: "+"; font-size: 20px; line-height: 1; }
  .ltoc details[open] summary::after { content: "−"; }
  .ltoc details ol { display: block; padding: 0 16px 8px; }
  .ltoc li:last-child { border-bottom: 0; }
}
</style>"""


def p_legal(path):
    page = open(os.path.join(ROOT, path), encoding='utf-8').read()
    a = page.index('<main'); a = page.index('>', a) + 1
    m = page[a:page.index('</main>')]
    if '<!-- ai-door:start -->' in m:
        m = m[:m.index('<!-- ai-door:start -->')]
    h1 = text(re.search(r'<h1[^>]*>(.*?)</h1>', m, re.S).group(1))
    sub = re.search(r'<div class="sub">(.*?)</div>', m, re.S)
    sub = sub.group(1).strip() if sub else ''
    m = re.sub(r'<header>.*?</header>', '', m, count=1, flags=re.S)

    # politique : un h2 masqué puis des h3 numérotés → les h3 numérotés deviennent les titres de section
    m = re.sub(r'<h2 class="msd-visually-hidden">.*?</h2>\s*', '', m, flags=re.S)
    if not re.search(r'<h2[\s>]', m):
        m = re.sub(r'<h3>(\s*\d+\s*—.*?)</h3>', r'<h2>\1</h2>', m, flags=re.S)
    # cartes → sections simples
    m = re.sub(r'<(section|footer) class="card"[^>]*>', '<div class="lsec">', m)
    m = re.sub(r'</(section|footer)>', '</div>', m)
    m = re.sub(r'<br\s*/?>', '', m)
    m = m.replace('class="footer-legal"', 'class="llinks"')
    m = re.sub(r'\s(?:class="js-email-link"|data-u="[^"]*"|data-d="[^"]*")', '', m)

    heads = []
    def hid(mm):
        attrs, inner = mm.group(1), mm.group(2)
        i = re.search(r'id="([^"]+)"', attrs)
        i = i.group(1) if i else slugify(inner)
        heads.append((i, re.sub(r'^\d+\s*—\s*', '', text(inner))))
        return f'<h2 id="{i}">{inner}</h2>'
    m = re.sub(r'<h2([^>]*)>(.*?)</h2>', hid, m, flags=re.S)
    toc = ''.join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in heads)
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="/{p}"{cur if p == path else ""}>{n}</a>' for p, n in NAMES.items())

    hero = f"""<div class="aprog" aria-hidden="true"></div>
  <section class="arthero lhero">
    <div class="wrap">
      <nav class="arthero__crumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span aria-hidden="true">/</span><span>{esc(h1)}</span></nav>
      <span class="arthero__tag">Informations légales</span>
      <h1 class="h1">{esc(h1)}</h1>
      {f'<p class="lhero__lead">{sub}</p>' if sub else ''}
      <nav class="lhero__nav" aria-label="Pages légales">{nav}</nav>
    </div>
  </section>"""
    body = f"""<section class="artbody">
    <div class="wrap artgrid">
      <aside class="arttoc ltoc"><details open><summary class="arttoc__label">Sommaire</summary><ol>{toc}</ol></details></aside>
      <article class="prose lprose">{m}</article>
    </div>
  </section>"""
    js = """<script>(function(){ var d = document.querySelector('.ltoc details'); if (!d) return;
  var mq = matchMedia('(max-width: 900px)'); function set(){ d.open = !mq.matches; }
  set(); mq.addEventListener('change', set);
  d.querySelector('summary').addEventListener('click', function(e){ if (!mq.matches) e.preventDefault(); });
  d.querySelectorAll('ol a').forEach(function(a){ a.addEventListener('click', function(){ if (mq.matches) d.open = false; }); });
})();</script>"""
    return [P.ARTICLE_CSS, LEGAL_CSS, hero, body, CASE_JS, js]


def build_legal(rewrite_links):
    sh = Shell(P.EXTRA_CSS)
    home = sh.home
    n = 0
    for path in LEGAL:
        live = open(os.path.join(ROOT, path), encoding='utf-8').read()
        live_head = live[live.index('<head>'):live.index('</head>')]
        head = '<head>\n<meta name="robots" content="noindex, nofollow">\n' + head_seo(live_head) + '\n' + sh.base_head
        main = '\n\n  '.join(p for p in p_legal(path) if p)
        page = home[:home.index('<head>')] + head + home[sh.h1:sh.m0e] + '\n  ' + main + '\n' + home[sh.m1:]
        page = rewrite_links(page, os.path.dirname(path))
        dst = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(page)
        n += 1
    return n
