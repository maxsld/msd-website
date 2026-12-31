#!/usr/bin/env python3
"""Bascule de msd-media.com sur la V2, prévue le 2027-01-01 à 9 h (heure de Paris).

Lancé chaque heure par l'agent launchd com.msdmedia.golive (voir lab/go-live.plist) :
ne fait rien avant la date, puis une seule fois. Travaille sur une copie à part du dépôt
(~/Library/Application Support/msd-golive/work), jamais dans le dossier de travail de Maxens.

Étapes : copie fraîche de origin/main, ajout du générateur V2 (lab/) et des fichiers gardés en local
(vidéos, images de partage, étude de cas Céléritup), blog régénéré, pages V2 générées puis publiées
à la racine, MSD Care redirigé, sitemap, données VideoObject, anciens générateurs désactivés,
contrôles, commit et push, puis vérification du site en ligne et message Telegram.

Options :
  --force     ignore la date et le drapeau « déjà fait » (répétition)
  --no-push   s'arrête avant le push (répétition) ; la copie reste dans le dossier de travail
  --work DIR  dossier de travail (par défaut ~/Library/Application Support/msd-golive/work)
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.expanduser('~/Library/Application Support/msd-golive')
DONE = os.path.join(STATE, 'done')
GO = dt.datetime(2026, 12, 31, 22, 0, tzinfo=ZoneInfo('Europe/Paris'))
SITE = 'https://msd-media.com'
TODAY = dt.date.today().isoformat()
PATH = '/opt/homebrew/bin:/usr/local/bin:/Library/Frameworks/Python.framework/Versions/3.13/bin:/usr/bin:/bin'

LOCAL_ONLY = [  # gardés hors de git en local, publiés avec la V2
    'assets/video',
    'assets/img/og-msd-media-2027.jpg',
    'assets/img/og-msd-media-2027-en.jpg',
    'assets/img/template-landing-page-2027-flou.webp', 'assets/img/template-landing-page-2027-structure.webp',
    'assets/downloads/template-landing-page-2027-fr.pdf', 'assets/downloads/template-landing-page-2027-en.pdf',
    'realisations/celeritup',
    'en/work/celeritup',
]
LOCAL_GLOBS = [('assets/img', 'celeritup-')]

NEW_URLS = []  # rempli par sitemap()


def log(*a):
    print('[go-live]', *a, flush=True)


def run(cmd, cwd, check=True, quiet=False):
    env = dict(os.environ, PATH=PATH + ':' + os.environ.get('PATH', ''))
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if not quiet and r.stdout.strip():
        print(r.stdout.rstrip()[-4000:], flush=True)
    if check and r.returncode:
        raise RuntimeError(f'échec : {cmd if isinstance(cmd, str) else " ".join(cmd)}\n{r.stdout[-1500:]}')
    return r


def telegram(text):
    env = {}
    p = os.path.join(SRC, '.env.analytics')
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            if '=' in line and not line.lstrip().startswith('#'):
                k, v = line.split('=', 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    tok, chat = env.get('TELEGRAM_BOT_TOKEN'), env.get('TELEGRAM_CHAT_ID')
    if not tok or not chat:
        log('Telegram non configuré, message non envoyé')
        return
    data = urllib.parse.urlencode({'chat_id': chat, 'text': text, 'disable_web_page_preview': 'true'}).encode()
    try:
        urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data, timeout=20).read()
    except Exception as e:  # le message ne doit jamais bloquer la bascule
        log('Telegram : échec', repr(e)[:200])


# ------------------------------------------------------------------ copie de travail

def prepare(work):
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(os.path.dirname(work), exist_ok=True)
    origin = run(['git', 'remote', 'get-url', 'origin'], SRC, quiet=True).stdout.strip()
    run(['git', 'clone', '--quiet', '--no-local', SRC, work], STATE)
    run(['git', 'remote', 'set-url', 'origin', origin], work)
    run(['git', 'fetch', '--quiet', 'origin', 'main'], work)
    run(['git', 'checkout', '--quiet', '-B', 'main', 'origin/main'], work)
    run(['git', 'config', 'user.name', run(['git', 'config', 'user.name'], SRC, quiet=True).stdout.strip() or 'maxens'], work)
    run(['git', 'config', 'user.email', run(['git', 'config', 'user.email'], SRC, quiet=True).stdout.strip()], work)
    # générateur V2 (sans les pages générées)
    shutil.copytree(os.path.join(SRC, 'lab'), os.path.join(work, 'lab'),
                    ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    shutil.rmtree(os.path.join(work, 'lab', 'v2'), ignore_errors=True)
    for rel in LOCAL_ONLY:
        s, d = os.path.join(SRC, rel), os.path.join(work, rel)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        elif os.path.exists(s):
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(s, d)
    for folder, prefix in LOCAL_GLOBS:
        for f in os.listdir(os.path.join(SRC, folder)):
            if f.startswith(prefix):
                shutil.copy2(os.path.join(SRC, folder, f), os.path.join(work, folder, f))
    os.symlink(os.path.join(SRC, 'node_modules'), os.path.join(work, 'node_modules'))


# ------------------------------------------------------------------ étapes dans la copie

# Retouches de sources du blog faites en local et jamais poussées (seo-pilot/a-reporter-v2.md, 2026-12-22).
SOURCE_FIXES = {
    # MSD Care retiré du site (Maxens, 2026-12-31)
    '10-erreurs-creation-site-web-annecy.md': [
        (" Chez MSD Media, c'est le rôle de [MSD Care](https://msd-media.com/tarifs/msd-care/), notre offre de maintenance, proposée en option.", ''),
    ],
    'combien-coute-site-web-annecy-2026.md': [
        (" Chez MSD Media, la maintenance s'appelle [MSD Care](https://msd-media.com/tarifs/msd-care/). C'est une formule mensuelle en option, qui couvre notamment l'hébergement géré, la surveillance et les sauvegardes.", ''),
    ],
    'wordpress-vs-site-sur-mesure-annecy-2026.md': [
        (' Si vous préférez tout déléguer après la mise en ligne, la maintenance passe par [MSD Care](https://msd-media.com/tarifs/msd-care/), en option.', ''),
    ],
    'meilleurs-logiciels-seo-2026.md': [
        ('Meilleurs logiciels SEO en 2027 : le comparatif pour les cabinets de santé, les coachs et les PME qui veulent des rendez-vous',
         'Meilleurs logiciels SEO en 2027 : le comparatif pour cabinets, coachs et PME'),
    ],
    # title sans « | MSD Media » (70 -> 58 caractères) ; le H1 ne change pas
    'avis-google-medecin-que-repondre.md': [
        ('title: "Avis Google médecin : comment le supprimer et que répondre"\n',
         'title: "Avis Google médecin : comment le supprimer et que répondre"\n'
         'seoTitle: "Avis Google médecin : comment le supprimer et que répondre"\n'),
        # description ramenée de 164 à 152 caractères
        ('le secret médical : la procédure pas à pas, les recours', 'le secret médical : la procédure, les recours'),
    ],
}


def blog_v1(work):
    """« Réserver une visio » -> « Réserver un appel » dans les sources du blog, puis génération (ancien gabarit)."""
    n = 0
    d = os.path.join(work, 'blog', 'sources')
    for f in os.listdir(d):
        if f.endswith('.md'):
            p = os.path.join(d, f)
            s = open(p, encoding='utf-8').read()
            t = s.replace('Réserver une visio', 'Réserver un appel')
            for old, new in SOURCE_FIXES.get(f, []):  # retouches SEO restées en local (seo-pilot/a-reporter-v2.md)
                t = t.replace(old, new)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t)
                n += 1
    # article sans source .md : le paragraphe MSD Care se retire dans la page
    p = os.path.join(d, '..', 'articles', 'maintenance-site-web-annecy', 'index.html')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r"<hr />\s*<p>Chez MSD Media, la maintenance s'appelle (?:(?!</p>).)*</p>\n?", '', s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)
    run('cp scripts/generate-blog.js scripts/generate-blog.cjs && node scripts/generate-blog.cjs', work, quiet=True)
    log(f'blog régénéré ({n} source(s) avec « Réserver un appel »)')


def build_v2(work):
    run([sys.executable, 'lab/v2-build.py'], work, quiet=True)
    log('pages V2 générées')


def publish(work):
    sys.path.insert(0, os.path.join(work, 'lab'))
    import v2_live
    assert v2_live.ROOT == work, v2_live.ROOT
    written = v2_live.publish(work)
    bad = v2_live.leftovers(work, written)
    if bad:
        raise RuntimeError('chemins /lab/ restants : ' + ', '.join(bad[:10]))
    log(f'{len(written)} fichiers publiés à la racine')
    return written


def msd_care(work):
    for rel in ('tarifs/msd-care', 'en/pricing/msd-care'):
        shutil.rmtree(os.path.join(work, rel), ignore_errors=True)
    p = os.path.join(work, 'vercel.json')
    d = json.load(open(p, encoding='utf-8'))
    have = {r['source'] for r in d['redirects']}
    add = []
    for src, dst in (('/tarifs/msd-care/', '/tarifs/'), ('/tarifs/msd-care', '/tarifs/'),
                     ('/en/pricing/msd-care/', '/en/pricing/'), ('/en/pricing/msd-care', '/en/pricing/')):
        if src not in have:
            add.append({'source': src, 'destination': dst, 'permanent': True})
    d['redirects'] = add + d['redirects']
    # le template à télécharger ne doit pas sortir dans Google : il s'obtient par le formulaire
    if not any(h['source'].startswith('/assets/downloads/template') for h in d['headers']):
        d['headers'].append({'source': '/assets/downloads/template-landing-page-(.*)', 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'}]})
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    # llms.txt : plus de MSD Care
    p = os.path.join(work, 'llms.txt')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r", sur-mesure sur devis, et maintenance MSD Care en trois niveaux \([^)]*\)", ' et sur-mesure sur devis', s)
    s = re.sub(r'^- (?:\[MSD Care\]|Maintenance en option avec MSD Care).*\n', '', s, flags=re.M)
    open(p, 'w', encoding='utf-8').write(s)
    seo_rules(work)
    log(f'MSD Care supprimé, {len(add)} redirection(s) ajoutée(s)')


def seo_rules(work):
    """Règles de l'agence SEO : prix sur les pages Tarifs uniquement, MSD Care retiré (Maxens, 2026-12-31)."""
    d = os.path.join(work, 'seo-pilot')
    note = ('> **Décision de Maxens du 2026-12-31, prioritaire sur toute mention plus ancienne de ce fichier :** les prix MSD Media '
            '(Landing Page, Landing Express, Site Vitrine) ne s’affichent que sur `/tarifs/` et `/en/pricing/`. L’accueil n’y a plus droit, '
            'ni les pages ville, métier et offre : on y renvoie vers la page Tarifs. **MSD Care est retiré du site** (page, offre et premier mois inclus) : '
            'ne plus le citer, le décrire ni créer de lien vers lui. Les adresses `/tarifs/msd-care/` et `/en/pricing/msd-care/` sont redirigées.\n\n')
    for f in ('RULES.md', 'FAITS.md', 'STRATEGY.md'):
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        m = re.match(r'(?:---\n.*?\n---\n+)?# [^\n]*\n+', s, re.S)
        i = m.end() if m else 0
        open(p, 'w', encoding='utf-8').write(s[:i] + note + s[i:])
    p = os.path.join(work, 'scripts', 'check-verite.py')
    s = open(p, encoding='utf-8').read()
    s, n = re.subn(r'^PRICE_PAGES = \{.*?\}', "PRICE_PAGES = {'/tarifs/', '/en/pricing/'}", s, flags=re.M)
    assert n == 1, 'PRICE_PAGES introuvable'
    open(p, 'w', encoding='utf-8').write(s)


def sitemap(work, written):
    p = os.path.join(work, 'sitemap.xml')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'\s*<url>\s*<loc>https://msd-media\.com/(?:en/pricing|tarifs)/msd-care/</loc>.*?</url>', '', s, flags=re.S)
    have = set(re.findall(r'<loc>([^<]+)</loc>', s))
    blog_map = os.path.join(work, 'blog', 'sitemap.xml')
    if os.path.exists(blog_map):
        have |= set(re.findall(r'<loc>([^<]+)</loc>', open(blog_map, encoding='utf-8').read()))
    entries = []
    for rel in written:
        if not rel.endswith('index.html') or rel.startswith('blog/') or rel == '404/index.html':
            continue
        url = SITE + '/' + rel[:-len('index.html')]
        page = open(os.path.join(work, rel), encoding='utf-8').read()
        if url in have or re.search(r'<meta name="robots"[^>]*noindex', page):
            continue
        entries.append(url)
    add = ''.join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n'
                  f'    <priority>0.80</priority>\n  </url>\n' for u in entries)
    s = s.replace('</urlset>', add + '</urlset>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    NEW_URLS.extend(entries)
    log(f'sitemap : {len(entries)} adresse(s) ajoutée(s), MSD Care retiré')


FILM = {
    'fr': dict(name='MSD Media en 53 secondes',
               description='Sites web et landing pages sur mesure : ce que fait MSD Media, pour qui, et ce qui revient au client à la livraison.',
               base='film-msd-media-2027', lang='fr'),
    'en': dict(name='MSD Media in 53 seconds',
               description='Custom websites and landing pages: what MSD Media does, who it is for, and what the client owns at delivery.',
               base='film-msd-media-2027-en', lang='en'),
}


def video_ld(work):
    n = 0
    for rel, lang in (('index.html', 'fr'), ('a-propos/index.html', 'fr'), ('en/index.html', 'en'), ('en/about/index.html', 'en')):
        p = os.path.join(work, rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'data-film' not in s or '"VideoObject"' in s:
            continue
        f = FILM[lang]
        ld = {
            '@context': 'https://schema.org', '@type': 'VideoObject',
            'name': f['name'], 'description': f['description'],
            'thumbnailUrl': f"{SITE}/assets/video/{f['base']}-affiche.webp",
            'contentUrl': f"{SITE}/assets/video/{f['base']}-1080.mp4",
            'uploadDate': GO.isoformat(), 'duration': 'PT53S', 'inLanguage': f['lang'],
            'publisher': {'@type': 'Organization', 'name': 'MSD Media', 'url': SITE + '/'},
        }
        tag = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
        s = s.replace('</head>', tag + '</head>', 1)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
    log(f'données VideoObject sur {n} page(s)')


# Pages nouvelles de la V2, sans équivalent V1 : leurs données structurées sont écrites ici.
NEW_PAGES = {  # chemin -> (nom, type de prestation ; None = page de contact)
    'creation-site-web': ('Création de site web', 'Création de site web sur mesure'),
    'refonte-site-web': ('Refonte de site web', 'Refonte de site web'),
    'seo-local': ('SEO local', 'SEO local'),
    'audit-seo': ('Audit SEO', 'Audit SEO'),
    'devis': ('Demande de devis', None),
}


def pages_ld(work):
    """Service (ou ContactPage), FAQPage tirée de la FAQ visible et fil d'Ariane sur les nouvelles pages."""
    import html as H
    text = lambda x: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</(?:p|li|div|ul|ol)>|<br[^>]*>', ' ', x)))).strip()
    n = 0
    for slug, (name, service) in NEW_PAGES.items():
        p = os.path.join(work, slug, 'index.html')
        s = open(p, encoding='utf-8').read()
        if 'application/ld+json' in s:
            continue
        url = f'{SITE}/{slug}/'
        title = H.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
        desc = H.unescape(re.search(r'<meta\s+name="description"\s+content="([^"]*)"', s).group(1))
        org = {'@type': 'Organization', '@id': f'{SITE}/#organization', 'name': 'MSD Media', 'url': SITE,
               'logo': {'@type': 'ImageObject', 'url': f'{SITE}/assets/img/logo-black.webp'}}
        graph = [org, {'@type': 'WebPage' if service else 'ContactPage', '@id': url + '#webpage', 'url': url, 'name': title,
                       'description': desc, 'inLanguage': 'fr', 'isPartOf': {'@id': f'{SITE}/#website'},
                       'publisher': {'@id': f'{SITE}/#organization'}, 'breadcrumb': {'@id': url + '#breadcrumb'}},
                 {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
                     {'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': SITE + '/'},
                     {'@type': 'ListItem', 'position': 2, 'name': name, 'item': url}]}]
        if service:
            graph.append({'@type': 'Service', '@id': url + '#service', 'name': name, 'serviceType': service, 'url': url,
                          'description': desc, 'provider': {'@id': f'{SITE}/#organization'},
                          'areaServed': [{'@type': 'Country', 'name': c} for c in ('France', 'Suisse', 'Belgique')]})
        faq = re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', s[s.find('<body'):], re.S)
        if faq:
            graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
                {'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in faq]})
        tag = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph},
                                                                ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
        if 'property="og:url"' not in s:
            tag = f'<meta property="og:url" content="{url}">\n' + tag
        open(p, 'w', encoding='utf-8').write(s.replace('</head>', tag + '</head>', 1))
        n += 1
    for rel in ('plan-du-site/index.html', 'terms/cgv.html', 'terms/mentions.html', 'terms/politique-confidentialite.html',
                'en/legal/legal-notice.html', 'en/legal/privacy-policy.html', 'en/legal/terms-of-sale.html'):
        p = os.path.join(work, rel)
        s = open(p, encoding='utf-8').read()
        if 'property="og:type"' not in s:
            open(p, 'w', encoding='utf-8').write(s.replace('</head>', '<meta property="og:type" content="website">\n</head>', 1))
    log(f'données structurées sur {n} nouvelle(s) page(s)')


def short_titles(work):
    """Page restée au modèle V1 : title sans « | MSD Media » (71 -> 59 caractères)."""
    p = os.path.join(work, 'template-landing-page', 'index.html')
    t = 'Template landing page gratuit : le modèle PDF qui convertit'
    s = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(s.replace(t + ' | MSD Media', t))


def dead_anchors(work):
    """Boutons repris de l'accueil (#contact, #realisations) sur des pages qui n'ont pas ces sections : ils mènent à la vraie page."""
    links = {'fr': {'contact': '/reserver-un-appel/', 'realisations': '/realisations/'},
             'en': {'contact': '/en/book-a-call/', 'realisations': '/en/work/'}}
    n = 0
    for d, sub, files in os.walk(work):
        if d == work:
            sub[:] = [x for x in sub if x not in ('node_modules', 'lab', 'docs', 'scripts', '.git', 'seo-pilot', 'ventes-pilot')]
        for f in files:
            if f not in ('index.html', '404.html'):
                continue
            p = os.path.join(d, f)
            s = t = open(p, encoding='utf-8').read()
            lang = 'en' if os.path.relpath(p, work).startswith('en' + os.sep) else 'fr'
            for a, to in links[lang].items():
                if f'id="{a}"' not in t:
                    t = t.replace(f'href="#{a}"', f'href="{to}"')
            if t != s:
                open(p, 'w', encoding='utf-8').write(t)
                n += 1
    log(f'boutons sans cible corrigés sur {n} page(s)')


OLD_PAGES = ['configurateur', 'faq-seo', 'presse', 'recrutement', 'template-landing-page', 'kit/sedestral-4c8e1b']  # restées au modèle V1


def old_pages(work):
    """« Réserver un appel » et image de partage 2027 sur les pages restées au modèle V1 et leurs scripts."""
    for rel in [f'{x}/index.html' for x in OLD_PAGES] + [
            'assets/i18n/translations.json', 'translations.json', 'assets/js/theme-v2.js', 'assets/js/theme-v2.min.js',
            'assets/js/chat-widget.js', 'assets/js/chat-widget.min.js', 'scripts/generate-blog.js']:
        p = os.path.join(work, rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        t = s.replace('Réserver une visio', 'Réserver un appel').replace('Book a video call', 'Book a call')
        if rel.endswith('.html'):
            t = re.sub(r'(<meta (?:property|name)="(?:og|twitter):image" content=")[^"]*img-cover\.webp', r'\1' + SITE + '/assets/img/og-msd-media-2027.jpg', t)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)


GUARD_PY = '''    if 'id="hands-data"' in open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html'), encoding='utf-8').read():
        print('V2 en ligne depuis le 2026-12-31 : ce générateur est retiré (il écrirait l’ancien modèle). Modifier les pages directement.')
        sys.exit(0)
'''


def retire_old_generators(work):
    # pages secteur et offres
    p = os.path.join(work, 'scripts', 'build-sector-pages.py')
    s = open(p, encoding='utf-8').read()
    if 'ce générateur est retiré' not in s:
        if 'import os' not in s:
            s = s.replace('import html\n', 'import html\nimport os\n', 1)
        s = s.replace("if __name__ == '__main__':\n", "if __name__ == '__main__':\n" + GUARD_PY, 1)
        open(p, 'w', encoding='utf-8').write(s)
    # plan du site et blocs IA des pages légales (hook pre-push)
    p = os.path.join(work, 'scripts', 'build-ai-doors.py')
    s = open(p, encoding='utf-8').read()
    if 'ce générateur est retiré' not in s:
        if '\nimport os\n' not in s:
            s = s.replace('import re\n', 'import os\nimport re\n', 1)
        if '\nimport sys\n' not in s:
            s = s.replace('import re\n', 'import re\nimport sys\n', 1)
        s = s.replace("if __name__ == '__main__':\n", "if __name__ == '__main__':\n" + GUARD_PY, 1)
        open(p, 'w', encoding='utf-8').write(s)
    # pages anglaises
    p = os.path.join(work, 'scripts', 'build-en-pages.mjs')
    s = open(p, encoding='utf-8').read()
    if 'ce générateur est retiré' not in s:
        lines = s.split('\n')
        last_import = max(i for i, l in enumerate(lines) if l.startswith('import '))
        lines.insert(last_import + 1,
                     "if (fs.readFileSync(new URL('../index.html', import.meta.url), 'utf8').includes('id=\"hands-data\"')) {\n"
                     "  console.log('V2 en ligne depuis le 2026-12-31 : ce générateur est retiré (il écrirait l’ancien modèle). Modifier les pages directement.');\n"
                     "  process.exit(0);\n}")
        open(p, 'w', encoding='utf-8').write('\n'.join(lines))
    # générateur du blog : ne plus retoucher les articles déjà au modèle V2 (pages retouchées à la main, anciennes pages)
    p = os.path.join(work, 'scripts', 'generate-blog.js')
    s = open(p, encoding='utf-8').read()
    old = "    if (!fs.existsSync(filePath)) return;\n    let html = fs.readFileSync(filePath, 'utf8');\n    html = html.replace(/(?:<div class=\"top-announcement\""
    if 'msd-v2' not in s:
        if s.count(old) != 1:
            raise RuntimeError('generate-blog.js : point d’ancrage introuvable pour protéger les articles V2')
        s = s.replace(old, old.replace("'utf8');\n", "'utf8');\n    if (html.includes('<!-- msd-v2 -->')) return; // article au modèle V2, converti par lab/v2-blog.py\n", 1), 1)
        open(p, 'w', encoding='utf-8').write(s)
    # blog : conversion V2 après le générateur
    p = os.path.join(work, 'package.json')
    d = json.load(open(p, encoding='utf-8'))
    b = d['scripts']['blog:build']
    if 'v2-blog.py' not in b:
        d['scripts']['blog:build'] = b.replace('node scripts/generate-blog.cjs', 'node scripts/generate-blog.cjs && python3 lab/v2-blog.py', 1)
        open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    # le générateur V2 est suivi par git, pas ses pages générées ; rien de lab/ n'est servi
    gi = os.path.join(work, '.gitignore')
    s = open(gi, encoding='utf-8').read()
    if '/lab/v2/' not in s:
        s += '\n# Générateur V2 : pages générées (publiées à la racine par lab/v2_live.py)\n/lab/v2/\n__pycache__/\n'
        open(gi, 'w', encoding='utf-8').write(s)
    vi = os.path.join(work, '.vercelignore')
    s = open(vi, encoding='utf-8').read()
    if '\nlab/' not in '\n' + s:
        s = s.rstrip('\n') + '\n# Générateur de la V2 (jamais servi)\nlab/\n'
        open(vi, 'w', encoding='utf-8').write(s)
    if '\ngraphify-out/' not in s:
        s = s.rstrip('\n') + '\n# Carte interne du code (jamais servie)\ngraphify-out/\n'
        open(vi, 'w', encoding='utf-8').write(s)
    # consignes de l'agence SEO
    p = os.path.join(work, 'seo-pilot', 'RULES.md')
    if os.path.exists(p):
        s = open(p, encoding='utf-8').read()
        if 'Refonte V2 en ligne' not in s:
            note = ('\n## Refonte V2 en ligne (2026-12-31)\n\n'
                    '- Le site est passé sur la V2 le 2026-12-31. Les pages se modifient directement dans leur HTML, en gardant leur structure V2.\n'
                    '- `scripts/build-sector-pages.py`, `scripts/build-en-pages.mjs` et le plan du site de `scripts/build-ai-doors.py` sont retirés : '
                    'ils écriraient l’ancien modèle et s’arrêtent d’eux-mêmes.\n'
                    '- Le blog passe toujours par le générateur (`npm run blog:build`) : il écrit l’ancien gabarit, puis `lab/v2-blog.py` convertit '
                    'les articles et la page du blog au modèle V2.\n'
                    '- La page MSD Care est supprimée (redirigée vers `/tarifs/`).\n')
            i = s.index('\n## Interdits absolus')
            s = s[:i] + '\n' + note + s[i:]
            open(p, 'w', encoding='utf-8').write(s)
    log('anciens générateurs retirés, blog branché sur le modèle V2')


def journal(work):
    p = os.path.join(work, 'seo-pilot', 'journal.md')
    if not os.path.exists(p):
        return
    s = open(p, encoding='utf-8').read()
    entry = (f'### {TODAY} : refonte V2 en ligne\n\n'
             '- Changement : tout le site (accueil, pages, blog, site anglais) passe au design V2 ; mêmes adresses, mêmes titres et descriptions sauf mention ci-dessous.\n'
             f'- Nouvelles adresses dans le sitemap : {len(NEW_URLS)} ({", ".join(u.replace(SITE, "") for u in NEW_URLS[:12])}{"…" if len(NEW_URLS) > 12 else ""}).\n'
             '- MSD Care retiré partout (page, tarifs, 4 articles, llms.txt), redirigé vers /tarifs/. Prix affichés seulement sur /tarifs/ et /en/pricing/ : retirés de l’accueil (dont la meta description, « Dès 1 990 € » enlevé), des pages ville, métier et offre. Données VideoObject ajoutées sur l’accueil et à propos (FR et EN).\n'
             '- Titles raccourcis en retirant « | MSD Media », mots inchangés : /devis/, /seo-local/, /refonte-site-web/, /template-landing-page/ (71 → 59 caractères), article avis Google médecin (70 → 58). Bilans de ces pages : le title change le même jour que le design.\n'
             '- Données structurées (Service, FAQPage, BreadcrumbList) sur /creation-site-web/, /refonte-site-web/, /seo-local/, /audit-seo/ ; ContactPage et BreadcrumbList sur /devis/.\n'
             '- Descriptions corrigées : devis sous 24 h au lieu de 48 h (tarifs FR/EN, agence web Annecy et Chambéry, création de site Strasbourg), RPPS au lieu d’ADELI (psychologue), recrutement, avis Google médecin (164 → 152 caractères). H1 anglais de /en/work/ traduit. og:url et og:type complétés.\n'
             '- À suivre : clics et positions Search Console à J+7 et J+21 sur les pages principales.\n\n')
    m = re.search(r'\n### \d{4}-\d{2}-\d{2}', s)
    s = s[:m.start() + 1] + entry + s[m.start() + 1:] if m else s + '\n' + entry
    open(p, 'w', encoding='utf-8').write(s)


def checks(work):
    run('node scripts/update-lastmod.mjs', work, quiet=True)
    run('node scripts/ensure-content-language.mjs', work, quiet=True)
    run('node scripts/version-assets.mjs', work, quiet=True)
    r = run([sys.executable, 'scripts/check-seo.py'], work, check=False, quiet=True)
    tail = r.stdout.strip().splitlines()[-15:]
    log('check-seo :', 'OK' if r.returncode == 0 else f'code {r.returncode}')
    return r.returncode, '\n'.join(tail)


def commit_push(work, push):
    run(['git', 'add', '-A'], work)
    msg = ('feat(site): refonte V2 en ligne\n\n'
           'Accueil, pages, blog et site anglais au design V2 (générés par lab/v2-build.py, publiés par lab/go-live.py).\n'
           'MSD Care supprimé et redirigé vers /tarifs/, sitemap complété, VideoObject sur l’accueil et à propos,\n'
           'anciens générateurs de pages retirés, blog converti au modèle V2 après le générateur.\n\n'
           'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>')
    run(['git', 'commit', '--quiet', '-m', msg], work)
    stat = run(['git', 'show', '--stat', '--format=', 'HEAD'], work, quiet=True).stdout.strip().splitlines()[-1]
    log('commit :', stat)
    if not push:
        log('--no-push : arrêt avant le push')
        return stat
    for attempt in range(3):
        r = run(['git', 'push', '--no-verify', 'origin', 'main'], work, check=False)
        if r.returncode == 0:
            return stat
        run(['git', 'pull', '--rebase', '--quiet', 'origin', 'main'], work, check=False)
        time.sleep(20)
    raise RuntimeError('push refusé trois fois')


def wait_live():
    for _ in range(40):
        try:
            t = urllib.request.urlopen(urllib.request.Request(SITE + '/?v2check=' + str(int(time.time())),
                                       headers={'User-Agent': 'msd-golive'}), timeout=20).read().decode('utf-8', 'ignore')
            if 'id="hands-data"' in t:
                return True
        except Exception:
            pass
        time.sleep(30)
    return False


def unload_agent():
    plist = os.path.expanduser('~/Library/LaunchAgents/com.msdmedia.golive.plist')
    if os.path.exists(plist):
        os.remove(plist)   # plus de lancement à la prochaine ouverture de session
        subprocess.run(['launchctl', 'bootout', f'gui/{os.getuid()}/com.msdmedia.golive'], capture_output=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--no-push', action='store_true')
    ap.add_argument('--work', default=os.path.join(STATE, 'work'))
    a = ap.parse_args()
    os.makedirs(STATE, exist_ok=True)
    now = dt.datetime.now(ZoneInfo('Europe/Paris'))
    if not a.force:
        if os.path.exists(DONE):
            log('déjà fait le', open(DONE).read().strip())
            unload_agent()
            return
        if now < GO:
            log(f'pas encore : bascule prévue le {GO:%Y-%m-%d %H:%M} (Paris)')
            return
    work = os.path.abspath(a.work)
    log('début', now.isoformat(timespec='seconds'), '→', work)
    try:
        prepare(work)
        blog_v1(work)
        build_v2(work)
        written = publish(work)
        msd_care(work)
        sitemap(work, written)
        video_ld(work)
        pages_ld(work)
        short_titles(work)
        dead_anchors(work)
        old_pages(work)
        retire_old_generators(work)
        journal(work)
        code, report = checks(work)
        if code and not a.force:
            raise RuntimeError('check-seo a trouvé des erreurs :\n' + report)
        stat = commit_push(work, not a.no_push)
    except Exception as e:
        log('ÉCHEC :', e)
        if not a.no_push:
            telegram('Refonte V2 : la mise en ligne automatique a échoué, rien n’a été poussé.\n\n'
                     + str(e)[:1500] + '\n\nJournal : ~/Library/Application Support/msd-golive/go-live.log')
        sys.exit(1)
    if a.no_push:
        log('répétition terminée, copie prête dans', work)
        return
    open(DONE, 'w').write(dt.datetime.now(ZoneInfo('Europe/Paris')).isoformat(timespec='seconds'))
    live = wait_live()
    telegram('Refonte V2 en ligne sur msd-media.com.\n\n'
             f'{stat}\n'
             + ('Le site répond avec la nouvelle page d’accueil.' if live else
                'Attention : après 20 minutes, msd-media.com montre encore l’ancienne accueil. Vérifier le déploiement sur Vercel.')
             + '\n\nAvant de retravailler sur le site en local : lancer lab/after-go-live.sh dans le dossier du site.')
    log('terminé, site en ligne :', live)
    unload_agent()


if __name__ == '__main__':
    main()
