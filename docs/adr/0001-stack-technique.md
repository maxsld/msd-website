# 0001. Stack technique constatée

- **Statut** : constatée (décision antérieure à cette documentation)
- **Date** : 2026-12-02

## Contexte

Ce projet existait avant la mise en place du dossier `docs/`. Cet ADR consigne la stack telle qu'elle est constatée dans le code le 2026-12-02, pour servir de point de départ aux décisions suivantes.

## Décision

- Technologies : Playwright.
- Hébergement et intégration continue : Vercel, GitHub Actions (build-blog.yml, index-on-deploy.yml, seo-pilot.yml, seo-quotidien.yml, uptime-monitor.yml, version-assets.yml).
- Dépendances principales : @anthropic-ai/sdk, google-auth-library, nodemailer, playwright.

## Raisons

Non documentées à l'origine. À compléter si elles sont connues (pourquoi cette stack plutôt qu'une autre).

## Conséquences

Toute évolution de cette stack (changement de framework, d'hébergement, de base de données) fait l'objet d'un nouvel ADR.
