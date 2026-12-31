#!/usr/bin/env python3
"""Blog au modèle V2, après la mise en ligne de la V2.

Lancé par `npm run blog:build`, juste après scripts/generate-blog.js : le générateur écrit les articles
et la page du blog sur l'ancien gabarit, puis ce script les convertit au modèle V2 sur place
(mêmes fonctions que lab/v2-build.py), avec le suivi des visites.

Sans effet tant que la V2 n'est pas en ligne (l'accueil index.html n'est pas encore celui de la V2).
"""
import importlib.util
import os
import shutil
import sys

LAB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(LAB)
sys.path.insert(0, LAB)

import v2_live  # noqa: E402


def main():
    home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    if v2_live.MARK not in home:
        print('[v2-blog] V2 pas encore en ligne : blog laissé sur l’ancien gabarit.')
        return
    spec = importlib.util.spec_from_file_location('v2build', os.path.join(LAB, 'v2-build.py'))
    vb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vb)
    import v2_pages
    shutil.rmtree(os.path.join(v2_live.OUT, 'blog'), ignore_errors=True)

    def is_v2(rel):
        p = os.path.join(ROOT, rel)
        return os.path.exists(p) and v2_live.MARK in open(p, encoding='utf-8').read()
    # articles que le générateur n'a pas réécrits (pages retouchées à la main, anciennes pages) : déjà au modèle V2
    kept = [s for s in v2_pages.ARTICLES if is_v2(f'blog/articles/{s}/index.html')]
    v2_pages.ARTICLES = [s for s in v2_pages.ARTICLES if s not in kept]
    n = v2_pages.build_articles(vb.rewrite_links) if v2_pages.ARTICLES else 0
    if not is_v2('blog/index.html'):
        sh = v2_pages.Shell(v2_pages.EXTRA_CSS)
        parts = v2_pages.PAGES['blog'](sh)
        sh.write('blog', '\n\n  '.join(p for p in parts if p), vb.rewrite_links)
    if kept:
        print(f'[v2-blog] {len(kept)} article(s) déjà au modèle V2, laissés tels quels : {", ".join(kept)}')
    vb.og_images()
    written = v2_live.publish(ROOT, prefix='blog', home=False)
    bad = v2_live.leftovers(ROOT, written)
    print(f'[v2-blog] {n} article(s) et la page du blog au modèle V2 ({len(written)} fichiers).')
    if bad:
        print('[v2-blog] ATTENTION, chemins /lab/ restants :', ', '.join(bad))
        sys.exit(1)


if __name__ == '__main__':
    main()
