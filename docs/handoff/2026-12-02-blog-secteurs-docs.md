# Passation du 2026-12-02 : blog, pages secteur et dossier docs

## Objectif de la session

Sur plusieurs jours (29 novembre au 2 décembre 2026) : suivi SEO, comparatif d'agences landing page, refonte des pages secteur, retrait du numéro de téléphone, nouvelle mise en page du blog, réécriture SEO/GEO de tous les articles, puis mise en place de `docs/`.

## Fait (en ligne)

- Comparatif `/blog/articles/meilleures-agences-landing-page/` (MSD Media 3e sur 9, faits relevés le 2026-12-01).
- Pages secteur `site-web-*` : structure resserrée, maquette de page à la place des photos de stock, 4 cartes au lieu de 7, visuels animés sur les cartes « Les pages que nous construisons », blocs métier sourcés sur 7 pages, écart unique entre sections (classe `sector-page--metier`).
- Numéro de téléphone retiré de tout le site (WhatsApp gardé).
- Blog : mise en page alignée sur la charte de l'accueil (barre latérale collante avec appel, appel au milieu, encadré de fin sur tous les articles), puis réécriture de 50 articles (23 en traitement complet, 27 en style seulement). Détail dans `seo-pilot/journal.md`, entrée du 2026-12-01 et 02.
- Liens La Fabrique du Net, Clutch et PagesJaunes dans le `sameAs`.

## En cours (local, non poussé)

- Ce dossier `docs/`, `CLAUDE.md` à la racine et `docs/` + `CLAUDE.md` ajoutés à `.vercelignore` (les anciens fichiers de `docs/` étaient publics sur msd-media.com).

## Prochaines étapes

1. Faire valider par Maxens le push de `docs/`, `CLAUDE.md` et `.vercelignore`.
2. Cinq décisions attendues de Maxens : page auteur `blog/articles/maxens-soldan/` (« plus de 30 clients », « appel gratuit », texte abîmé), citation du Dauphiné (« 100 % de clients satisfaits »), tableau 29 / 69 / 129 € de l'article maintenance, « 900 € » de l'article agence/freelance/no-code, FAQ de `/agence-web-annecy/` (« le compteur démarre au brief validé »).
3. Vers le 1er janvier 2027 : publier l'étude de cas Céléritup (brouillon exclu de git via `.git/info/exclude`, marche à suivre dans la mémoire du projet).
4. Bilans prévus par l'équipe SEO : 2026-12-07 (audit mensuel), 14, 21, 22 et 23 décembre (voir le journal).

## Pièges et points d'attention

- Les articles avec source se modifient dans `blog/sources/*.md` puis `npm run blog:build` ; les 11 anciens articles se modifient dans leur HTML.
- `scripts/build-sector-pages.py` ne se lance plus : il effacerait les sections ajoutées à la main.
- Le hook de pré-push ajoute un ou deux commits (lastmod, versions) : relancer `git push` jusqu'à `main...origin/main` à jour.
- `vercel.json` : on n'ajoute des redirections qu'à la fin, jamais en modifiant une existante (`check-retraits`).
- Pas de prix MSD Media hors de `/tarifs/` ; tout fait sur MSD Media doit être dans `seo-pilot/FAITS.md`.

## Commandes utiles

```
npm run blog:build
npm run seo:check
python3 scripts/check-verite.py
```
