# msd-website : index de la documentation

*Créé le 2026-12-02. À tenir à jour à chaque nouveau dossier ou document.*

## Le projet

Site de MSD Media (msd-media.com) : site statique HTML servi par Vercel, blog généré depuis `blog/sources/`, pilotes automatiques SEO, ventes et contenu (`seo-pilot/`, `ventes-pilot/`).

| | |
|---|---|
| Stack constatée | Playwright |
| Hébergement / CI | Vercel, GitHub Actions (build-blog.yml, index-on-deploy.yml, seo-pilot.yml, seo-quotidien.yml, uptime-monitor.yml, version-assets.yml) |
| Dépôt | https://github.com/maxsld/msd-website.git (branche `main`) |
| Historique | 590 commits, du 2026-12-02 au 2026-12-02 |

## Documentation (`docs/`)

| Chemin | Contenu |
|---|---|
| `docs/INDEX.md` | Ce fichier : la carte du projet et de sa documentation. |
| `docs/CHANGELOG.md` | Journal daté de tout ce qui a été fait, du plus récent au plus ancien. |
| `docs/adr/` | Décisions d'architecture, une par fichier (`NNNN-titre.md`), liste dans `docs/adr/README.md`. |
| `docs/handoff/` | Passations entre sessions de travail : où on en est, quoi faire ensuite. La plus récente fait foi. |
| `docs/analytics-dashboard-setup.md` | Mise en place du tableau de bord analytics. |
| `docs/liens-utm.md` | Liens UTM utilisés pour suivre les campagnes. |
| `docs/seo-article-checklist.md` | Ancienne liste de contrôle des articles (la référence actuelle est `seo-pilot/ARTICLE-GUIDE.md`). |
| `docs/seo-article-framework.md` | Ancien cadre de rédaction des articles (voir `seo-pilot/ARTICLE-GUIDE.md`). |
| `docs/seo-improvements-2026-10-28.md` | Améliorations SEO du 2026-10-28. |

## Documentation hors de `docs/`

| Chemin | Contenu |
|---|---|
| `seo-pilot/` | Agence SEO automatique : `RULES.md`, `STRATEGY.md`, `KPIS.md`, `FAITS.md` (faits validés sur MSD Media), `journal.md` (journal des changements SEO), `PROMPT.md` (routine du lundi). |
| `ventes-pilot/` | Équipe commerciale automatique (prospection, propositions). |
| `blog/sources/` | Sources Markdown des articles ; le HTML de `blog/articles/` est généré par `npm run blog:build`. |
| `data/` | Données des pages secteur et service (`sectors.json`, `services.json`). |
| `scripts/` | Génération du blog, pages anglaises, portes d'entrée IA, contrôles (`npm run seo:check`). |

## Structure du code

| Chemin | Nature |
|---|---|
| `.github/` | dossier, 6 fichier(s) |
| `404/` | dossier, 1 fichier(s) |
| `404.html` | fichier |
| `_fix_all.py` | fichier |
| `_fix_seo.py` | fichier |
| `_fix_seo_top1.py` | fichier |
| `a-propos/` | dossier, 1 fichier(s) |
| `ACTION-PLAN.md` | fichier |
| `affiliation/` | dossier, 1 fichier(s) |
| `agence-web-annecy/` | dossier, 1 fichier(s) |
| `agence-web-chambery/` | dossier, 1 fichier(s) |
| `agence-web-geneve/` | dossier, 1 fichier(s) |
| `agence-web-munich/` | dossier, 1 fichier(s) |
| `agence-web-strasbourg/` | dossier, 1 fichier(s) |
| `api/` | dossier, 8 fichier(s) |
| `assets/` | dossier, 524 fichier(s) |
| `AUDIT-2026-09-20-PARTIEL.md` | fichier |
| `audit-seo-annecy/` | dossier, 1 fichier(s) |
| `audit-seo-strasbourg/` | dossier, 1 fichier(s) |
| `blog/` | dossier, 96 fichier(s) |
| `business-workflow.mmd` | fichier |
| `configurateur/` | dossier, 1 fichier(s) |
| `confirmation-contact/` | dossier, 1 fichier(s) |
| `confirmation-reservation-appel/` | dossier, 1 fichier(s) |
| `contact/` | dossier, 1 fichier(s) |
| `contenu-pilot/` | dossier, 3 fichier(s) |
| `creation-landing-page/` | dossier, 1 fichier(s) |
| `creation-site-web-annecy/` | dossier, 1 fichier(s) |
| `creation-site-web-strasbourg/` | dossier, 1 fichier(s) |
| `data/` | dossier, 3 fichier(s) |
| `efce413a0bd22c8ad04ad561e64371e9.txt` | fichier |
| `en/` | dossier, 26 fichier(s) |
| `faq-seo/` | dossier, 1 fichier(s) |
| `floorplan/` | dossier, 32 fichier(s) |
| `FULL-AUDIT-REPORT.md` | fichier |
| `geo-tracking.md` | fichier |
| `glossaire/` | dossier, 1 fichier(s) |
| `graphify-out/` | dossier, 270 fichier(s) |
| `index.html` | fichier |
| `kit/` | dossier, 13 fichier(s) |
| … | liste tronquée à 40 entrées |

## Commandes

| Commande | Ce qu'elle lance |
|---|---|
| `npm run assets:build` | `node scripts/version-assets.mjs` |
| `npm run seo:check` | `python3 scripts/check-seo.py && node scripts/version-assets.mjs --check && node scripts/ch` |
| `npm run seo:browser-check` | `node scripts/check-browser.mjs && node scripts/check-conversions.mjs` |
| `npm run seo:prepare` | `npm run blog:build && node scripts/update-lastmod.mjs && npm run seo:check` |
| `npm run seo:sync-faq` | `python3 scripts/check-seo.py --sync-faq` |
| `npm run blog:build` | `cp scripts/generate-blog.js scripts/generate-blog.cjs && node scripts/generate-blog.cjs &&` |
| `npm run index:submit` | `node scripts/google-index.mjs --days=7` |
| `npm run index:dry-run` | `node scripts/google-index.mjs --days=7 --dry-run` |
| `npm run lastmod:update` | `node scripts/update-lastmod.mjs` |
| `npm run lastmod:dry-run` | `node scripts/update-lastmod.mjs --dry-run` |
| `npm run uptime:check` | `node scripts/uptime-monitor.mjs` |
| `npm run link-graph` | `node scripts/link-graph.mjs` |
| `npm run hooks:setup` | `git config core.hooksPath .githooks && echo 'Hooks installés ✓'` |
| `npm run years:check` | `node scripts/check-years.mjs` |
| `npm run assets:version` | `node scripts/version-assets.mjs` |
