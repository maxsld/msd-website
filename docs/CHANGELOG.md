# Journal des modifications : msd-website

Ce qui a été fait sur le projet, du plus récent au plus ancien. Une rubrique par jour (`## AAAA-MM-JJ`), une ligne par changement notable, écrite pour être comprise sans ouvrir le code.

## 2026-12-03

- Équipe SEO passée sur Fable : routines « Agence SEO hebdomadaire » et « Panel de visiteurs simulés » de Fable 5.1 à Fable 5.2 (réglage sur claude.ai), et `model: fable` pour 7 agents de `.claude/agents/` (analyste-data, analyste-concurrence, specialiste-ia, specialiste-conversion, redacteur-integrateur, responsable-editorial, relecteur-qualite). Technicien, auditeur-accessibilite et visiteur-panel restent sur Sonnet.

## 2026-12-02

- Mise en place du dossier `docs/` (index, journal, décisions d'architecture, passations).
- `scripts/seo-pilot-questions.mjs` : recherches de 4 mots ou plus regroupées par question, avec la page qui se classe et sa couverture (section, texte seulement, absente), décompte au-delà de la page 1, sortie `seo-pilot/data/questions.json` en plus du `.md` (préparation de la mise à jour de Google de décembre 2026).
- `docs/` et `CLAUDE.md` exclus de la mise en ligne (`.vercelignore`) : les anciens documents de `docs/` étaient publics.
- Du 29 novembre au 2 décembre : comparatif d'agences, refonte des pages secteur, retrait du numéro de téléphone, nouvelle mise en page et réécriture des articles du blog (détail dans `seo-pilot/journal.md`).

## Historique importé de git

Reconstitué automatiquement le 2026-12-02 à partir des 580 commits du dépôt (messages tels quels).

### 2026-12 (27 commits)

- 2026-12-02 : chore(sitemap): update lastmod [skip ci]
- 2026-12-02 : chore(assets): version CSS/JS
- 2026-12-02 : chore(sitemap): update lastmod [skip ci]
- 2026-12-02 : feat(blog): passage SEO/GEO et réécriture de tous les articles (réponse courte, FAQ, sources, style)
- 2026-12-01 : style(blog): même règle sur tous les articles (encadré de fin partout, encadrés et tableaux dans la charte)
- 2026-12-01 : style(blog): encadré auteur retiré des articles (demande de Maxens)
- 2026-12-01 : style(blog): articles alignés sur la charte de l'accueil, texte à la largeur du hero
- 2026-12-01 : feat(blog): mise en page de lecture et appels à l'action répartis sur les articles
- 2026-12-01 : chore(seo-pilot): logo Belotero gardé dans le mur de logos (décision de Maxens)
- 2026-12-02 : chore(seo-pilot): veille du 2026-12-02 [skip ci]
- 2026-12-01 : chore(contenu): post du 2026-12-02
- 2026-12-01 : chore(sitemap): update lastmod [skip ci]
- 2026-12-01 : style(secteurs): visuels animés sur les cartes « Les pages que nous construisons pour vous »
- 2026-12-01 : chore(sitemap): update lastmod [skip ci]
- 2026-12-01 : feat(secteurs): blocs métier sourcés sur 7 pages, 5 FAQ corrigées, statistique sans source retirée
- 2026-12-01 : style(secteurs): carrousel et bloc « Testez votre site » remis, écart unique entre les sections
- 2026-12-01 : chore(sitemap): update lastmod [skip ci]
- 2026-12-01 : feat(site): pages secteur restructurées, numéro de téléphone retiré de tout le site (WhatsApp gardé)
- 2026-12-01 : chore(assets): version de theme-v2.css sur toutes les pages
- 2026-12-01 : style(blog): encadré de fin d'article redessiné (bloc sombre, bouton blanc, lien vers la réservation)
- 2026-12-01 : chore(blog): numéro de téléphone retiré de l'en-tête des pages du blog (demande de Maxens)
- 2026-12-01 : chore(sitemap): update lastmod [skip ci]
- 2026-12-01 : chore(assets): version CSS/JS
- 2026-12-01 : chore(sitemap): update lastmod [skip ci]
- 2026-12-01 : feat(blog): comparatif honnête des meilleures agences landing page (MSD Media 3e sur 9)
- … et 2 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-11 (184 commits)

- 2026-11-30 : chore(seo-pilot): veille du 2026-11-30 [skip ci]
- 2026-11-30 : chore(blog): rebuild articles [skip ci]
- 2026-11-30 : feat(seo-pilot): corrections du 2026-11-30
- 2026-11-29 : chore(seo-pilot): relevés du 2026-11-29 [skip ci]
- 2026-11-29 : feat(seo): fiches La Fabrique du Net, Clutch et PagesJaunes reliées à l'organisation (sameAs)
- 2026-11-29 : chore(seo-pilot): priorité de Maxens pour le 2026-11-30, faire remonter les clics
- 2026-11-29 : feat(seo-pilot): relevé des questions élargi aux requêtes de 5 mots et aux questions
- 2026-11-29 : chore(panel): panel du 2026-11-29 [skip ci]
- 2026-11-29 : chore(contenu): post du 2026-11-30
- 2026-11-29 : chore(seo-pilot): veille du 2026-11-29 [skip ci]
- 2026-11-29 : feat(ventes): la routine n'envoie plus, elle prépare un brouillon Gmail par message validé
- 2026-11-29 : chore(blog): rebuild articles [skip ci]
- 2026-11-29 : chore(blog): termine le renommage de l'article 14 jours en 21 jours
- 2026-11-29 : chore(blog): rebuild articles [skip ci]
- 2026-11-29 : chore(assets): version CSS/JS
- 2026-11-29 : chore(sitemap): update lastmod [skip ci]
- 2026-11-29 : feat(en-tête): téléphone cliquable, menu Secteur complet et GTM après consentement
- 2026-11-29 : fix(contenu): suites du panel de 100 visiteurs (projet le plus proche, visio, incohérences)
- 2026-11-28 : chore(blog): rebuild articles [skip ci]
- 2026-11-29 : revert(blog): rétablit l'article creer-landing-page-14-jours, embarqué par erreur
- 2026-11-28 : chore(blog): rebuild articles [skip ci]
- 2026-11-29 : chore(assets): version CSS/JS
- 2026-11-29 : docs(ventes): « Site cassé » en objet préféré, variantes vraies pour un site hors ligne
- 2026-11-29 : chore(ventes): lot de prospection de test du 2026-11-29 [skip ci]
- 2026-11-29 : fix(ventes): citations vérifiées sur la page brute, et pas de faux constats techniques
- … et 159 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-10 (61 commits)

- 2026-10-30 : chore(sitemap): update lastmod [skip ci]
- 2026-10-30 : fix(content): prix MSD Media uniquement sur /tarifs/, faux cas clients retirés
- 2026-10-30 : chore(sitemap): update lastmod [skip ci]
- 2026-10-30 : feat(seo): pages villes redirigées, titres des pages Annecy et landing, signature auteur
- 2026-10-29 : chore(sitemap): update lastmod [skip ci]
- 2026-10-29 : feat(site): page création de landing page, CSS/JS minifiés par famille de pages, améliorations SEO
- 2026-10-27 : fix(site): taille du logo Radiesse dans le carrousel
- 2026-10-27 : feat(site): nouveau logo Radiesse (version officielle, passée en blanc)
- 2026-10-27 : chore(sitemap): update lastmod [skip ci]
- 2026-10-27 : feat(home): sous-titre qui commence par « Sites web & landing pages sur-mesure », H1 sur 3 lignes en mobile
- 2026-10-27 : chore(sitemap): update lastmod [skip ci]
- 2026-10-27 : feat(home): nouveau H1 « Le même impact qu'une grosse agence web, pour 15 000 € de moins. » pour tous, fin de l'A/B test
- 2026-10-26 : chore(sitemap): update lastmod [skip ci]
- 2026-10-26 : feat(home): A/B test du H1 (actuel vs « Le même impact qu'une grosse agence web, pour 15 000 € de moins. »)
- 2026-10-25 : chore(cwv): update history [skip ci]
- 2026-10-23 : fix(site): lien Instagram du footer vers le compte msdmedia.agency
- 2026-10-22 : chore(sitemap): update lastmod [skip ci]
- 2026-10-22 : feat(site): heure locale des bureaux dans le footer ; méthode : cadrage avec Maxens, seul interlocuteur
- 2026-10-22 : chore(sitemap): update lastmod [skip ci]
- 2026-10-22 : feat(blog): badge « Sources préférées » de Google en fin d'article et sur /blog/
- 2026-10-22 : chore(sitemap): update lastmod [skip ci]
- 2026-10-22 : feat(outils): aperçu Google, refonte des pages outils, outils dans le chatbot et le blog
- 2026-10-21 : chore(sitemap): update lastmod [skip ci]
- 2026-10-21 : feat(outils): 3 outils gratuits (audit express, ChatGPT peut-il lire mon site, générateur llms.txt)
- 2026-10-21 : feat(chat): prix seulement si demandés, corrections de ton ; espacement uniforme des sections
- … et 36 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-09 (87 commits)

- 2026-09-30 : chore(sitemap): update lastmod [skip ci]
- 2026-09-30 : Refactor code structure for improved readability and maintainability
- 2026-09-28 : chore(sitemap): update lastmod [skip ci]
- 2026-09-28 : fix(affiliation): page responsive sur mobile et tablette
- 2026-09-27 : chore(sitemap): update lastmod [skip ci]
- 2026-09-27 : feat(blog): article medecine esthetique + generateur resynchronise + correctifs Ahrefs
- 2026-09-27 : chore(cwv): update history [skip ci]
- 2026-09-26 : chore(sitemap): update lastmod [skip ci]
- 2026-09-26 : Revert "fix(realisations): chiffres mesures et lien mort sur l'etude HairTattoo"
- 2026-09-26 : fix(realisations): chiffres mesures et lien mort sur l'etude HairTattoo
- 2026-09-26 : revert(ava): retirer l'assistante du site
- 2026-09-26 : refactor(ava): deplacer l'endpoint sur le site
- 2026-09-25 : feat(ava): assistante conversationnelle sur la page d'accueil
- 2026-09-25 : Revert "style(footer): reduire les trois logos partenaires"
- 2026-09-25 : style(footer): reduire les trois logos partenaires
- 2026-09-25 : fix(affiliation): image expiree remplacee, badge Sortlist a 60 px
- 2026-09-25 : feat(secteur): visuels Unsplash pour la page medecine esthetique
- 2026-09-25 : chore(sitemap): update lastmod [skip ci]
- 2026-09-25 : feat(secteur): page dediee a la medecine esthetique
- 2026-09-25 : chore(sitemap): update lastmod [skip ci]
- 2026-09-25 : feat(realisations): RADIESSE apres Ultherapy, Agence 3XL retiree
- 2026-09-24 : fix(blog-trends): produire le rapport meme sans cle Anthropic
- 2026-09-24 : fix(ci): autoriser le rapport SEO hebdomadaire a pousser son historique
- 2026-09-24 : chore(sitemap): update lastmod [skip ci]
- 2026-09-24 : feat(perf): surveillance PageSpeed tous les 3 jours avec correction encadree
- … et 62 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-08 (44 commits)

- 2026-08-31 : chore(sitemap): update lastmod [skip ci]
- 2026-08-31 : Add "Recrutement" link to various pages and navigation sections
- 2026-08-31 : chore(sitemap): update lastmod [skip ci]
- 2026-08-31 : fix(styles): add border-radius to case study CTA button
- 2026-08-30 : feat(blog): article "Avis clients et UGC, autorité GEO" (2026)
- 2026-08-31 : fix(seo): link orphan agence-web-geneve and agence-web-montpellier pages
- 2026-08-31 : fix(tools): spread out link-graph layout, robust auto-fit
- 2026-08-31 : feat(tools): save link-graph visualization template
- 2026-08-31 : feat(tools): add internal link graph builder (private, not deployed)
- 2026-08-31 : chore(sitemap): update lastmod [skip ci]
- 2026-08-31 : fix(blog): repair corrupted pricing placeholders, dedupe near-identical content
- 2026-08-31 : chore(sitemap): update lastmod [skip ci]
- 2026-08-31 : fix(seo): redirect legacy /pages, /website, /call URLs still 404'd, sharpen CTR titles
- 2026-08-31 : chore(sitemap): update lastmod [skip ci]
- 2026-08-31 : feat(pitch-deck): add downloadable pitch deck (presse, affiliation, footer)
- 2026-08-30 : chore(blog): rebuild articles [skip ci]
- 2026-08-30 : feat(blog): article "Mise à jour Google août 2026" (spam update, réaction)
- 2026-08-29 : chore(sitemap): update lastmod [skip ci]
- 2026-08-29 : Add "Presse" link to navigation menus across multiple pages
- 2026-08-23 : feat(pricing): add detailed pricing comparison table and update email sending method
- 2026-08-23 : chore(sitemap): update lastmod [skip ci]
- 2026-08-23 : Add new blog post on Google AI Mode and its impact on traffic in 2026
- 2026-08-21 : chore(sitemap): update lastmod [skip ci]
- 2026-08-21 : feat(case-study): add call-to-action buttons to case study pages and update redirects in Vercel configuration
- 2026-08-21 : refactor(pricing): remove outdated pricing table and related content
- … et 19 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-07 (50 commits)

- 2026-07-30 : chore(sitemap): update lastmod [skip ci]
- 2026-07-30 : Revert "feat(blog): image de couverture unique + border-radius uniformisé à 0.2rem sur les pages d'articles"
- 2026-07-30 : Revert "chore(sitemap): update lastmod [skip ci]"
- 2026-07-30 : Revert "fix(layout): adjust width and gap settings for realisations-inner and grid layout"
- 2026-07-30 : fix(layout): adjust width and gap settings for realisations-inner and grid layout
- 2026-07-29 : chore(sitemap): update lastmod [skip ci]
- 2026-07-29 : feat(blog): image de couverture unique + border-radius uniformisé à 0.2rem sur les pages d'articles
- 2026-07-26 : fix(logos): passer l'écriture noire en blanc sur les logos du carrousel
- 2026-07-26 : fix(logos): mettre à jour les assets Ultherapy Prime et Radiesse
- 2026-07-26 : chore(sitemap): update lastmod [skip ci]
- 2026-07-26 : feat(logos): add Ultherapy Prime et Radiesse au carrousel clients
- 2026-07-21 : chore(sitemap): update lastmod [skip ci]
- 2026-07-21 : fix(seo): meta descriptions trop longues + bug WebPage.name copié-collé sur 65 pages + lazy-loading icônes IA
- 2026-07-17 : fix(video): restaurer la piste audio de la vidéo hero (perdue au ré-encodage)
- 2026-07-17 : chore(sitemap): update lastmod [skip ci]
- 2026-07-17 : feat(hero): update hero section layout and add subtitle for improved messaging chore(images): replace AVIF images with PNG format for compatibility refactor(script): enhance preview modal functionality and error handling
- 2026-07-17 : chore(sitemap): update lastmod [skip ci]
- 2026-07-17 : feat(realisations): enhance layout and styling for realisations section
- 2026-07-14 : chore(sitemap): update lastmod [skip ci]
- 2026-07-14 : feat(security): add Content Security Policy to enhance site security
- 2026-07-14 : revert(pricing): retirer la ligne prix du hero de la home (les schemas corrigés à 1 990 € restent)
- 2026-07-14 : chore(sitemap): update lastmod [skip ci]
- 2026-07-14 : feat(pricing): afficher « à partir de 1 990 € » sur le hero de la home
- 2026-07-13 : chore(sitemap): update lastmod [skip ci]
- 2026-07-13 : feat(blog): article « Combien coûte une refonte de site internet en 2026 ? »
- … et 25 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-06 (38 commits)

- 2026-06-30 : fix: disable Cal.com popup on mobile (<=768px)
- 2026-06-30 : chore(sitemap): update lastmod [skip ci]
- 2026-06-30 : fix: H1 mobile homepage + no cookie banner on mobile + auto-track mobile
- 2026-06-30 : chore(sitemap): update lastmod [skip ci]
- 2026-06-30 : feat: top 7 agences web Annecy + E-E-A-T byline + consent banner + content updates
- 2026-06-28 : chore(sitemap): update lastmod [skip ci]
- 2026-06-28 : Add article comparing WordPress and custom development for websites in Annecy
- 2026-06-28 : chore(sitemap): update lastmod [skip ci]
- 2026-06-28 : feat: Implement AI referrer detection and cookie consent management across multiple pages
- 2026-06-25 : chore(sitemap): update lastmod [skip ci]
- 2026-06-25 : Refactor code structure and remove redundant changes for improved clarity and maintainability
- 2026-06-20 : feat: enhance SEO report formatting with tables for better data presentation
- 2026-06-20 : feat: add script for sending weekly SEO report
- 2026-06-19 : chore(sitemap): update lastmod [skip ci]
- 2026-06-19 : fix: update hero titles and SEO metadata across multiple case study pages
- 2026-06-19 : chore(sitemap): update lastmod [skip ci]
- 2026-06-19 : fix: enhance SEO content across multiple pages with agency-specific details
- 2026-06-19 : chore(analytics): update Google Tag Manager ID for tracking
- 2026-06-19 : chore(sitemap): update lastmod [skip ci]
- 2026-06-19 : Add landing page for Ultherapy® Prime case study for Merz Aesthetics
- 2026-06-18 : chore(sitemap): update lastmod [skip ci]
- 2026-06-18 : Refactor code structure for improved readability and maintainability
- 2026-06-13 : chore(sitemap): update lastmod [skip ci]
- 2026-06-13 : SEO: content pruning, titles/descs optimization, sitemap cleanup
- 2026-06-11 : Remove English alternate link from index.html and update sitemap.xml by deleting the English URL entry.
- … et 13 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-05 (35 commits)

- 2026-05-29 : feat(etudes-de-cas): add 1re position Google to Carroz Sports and HairTattoo
- 2026-05-29 : feat(etudes-de-cas): add real business metrics to 3 case studies
- 2026-05-28 : fix(photo): object-position center 25% on a-propos
- 2026-05-28 : fix(photo): adjust object-position to center 10% on a-propos
- 2026-05-28 : fix(photo): object-position top on maxens-soldan image in a-propos
- 2026-05-28 : fix(photo): change blog maxens-soldan image ratio from 16/10 to 4/3
- 2026-05-28 : chore(sitemap): update lastmod [skip ci]
- 2026-05-28 : fix(photos): swap images on a-propos, set 16:10 ratio on blog article
- 2026-05-28 : chore(sitemap): update lastmod [skip ci]
- 2026-05-28 : Add metadata for articles and update sitemap with new last modified dates
- 2026-05-28 : feat(thin-content): noindex 24 non-core geo pages, enrich études de cas, update llms.txt
- 2026-05-21 : chore(sitemap): update lastmod [skip ci]
- 2026-05-21 : feat: add initial implementation of the "ChatGPT vous connaît ?" landing page with AI presence testing tool
- 2026-05-21 : chore(sitemap): update lastmod [skip ci]
- 2026-05-21 : feat: enhance CSS styles for realisations carousel and navigation, improve AI crawler accessibility, and update sitemap with new blog articles
- 2026-05-17 : feat: enhance hero section with dynamic word entries and logos for improved engagement
- 2026-05-17 : feat: update hero section wording for improved AI relevance and simplify rendering logic
- 2026-05-17 : feat: enhance hero section with dynamic word entries and update FAQ for ChatGPT visibility
- 2026-05-17 : feat: update button text for booking call and enhance CSS styles for navigation
- 2026-05-17 : feat(cookie-banner): remove GDPR cookie consent banner and related scripts
- 2026-05-17 : chore(sitemap): update lastmod [skip ci]
- 2026-05-17 : Add new article: "Site web pour vétérinaire à Annecy : le guide complet 2026" with SEO optimization and structured data
- 2026-05-16 : chore(sitemap): update lastmod [skip ci]
- 2026-05-16 : feat: update 404 page title, enhance landing page SEO content, and improve script functionality
- 2026-05-15 : feat(llms): enhance landing page section and add FAQ for AI engines
- … et 10 autre(s) commit(s) ce mois-là (`git log` pour le détail).

### 2026-04 (54 commits)

- 2026-04-30 : fix(schema): move aggregateRating+Review to LocalBusiness on 58 pages
- 2026-04-29 : chore(sitemap): update lastmod [skip ci]
- 2026-04-29 : fix(seo): broken link, duplicate title, VideoObject schema, render-blocking resources
- 2026-04-29 : chore(sitemap): update lastmod [skip ci]
- 2026-04-29 : fix(seo): rewrite titles, metas and FAQ for CTR and rich snippets (actions 1&2)
- 2026-04-29 : fix(index): add id attribute to founder section for improved accessibility
- 2026-04-29 : fix(blog): correct future dates and broken video in articles
- 2026-04-28 : chore(sitemap): update lastmod [skip ci]
- 2026-04-28 : Refactor code structure and remove redundant code blocks for improved readability and maintainability.
- 2026-04-28 : chore(sitemap): update lastmod [skip ci]
- 2026-04-28 : Update blog article on Maxens Soldan: revised title, publication date, and description; enhanced SEO metadata; improved content structure and clarity; added new image and tags.
- 2026-04-28 : fix(seo): block review profile photos from Google Images, allow mockups and key photos
- 2026-04-28 : fix(seo): block logo and favicon images from Google Images indexing
- 2026-04-27 : fix(ci): remove commit step from index-on-deploy, make GA4 credentials optional
- 2026-04-26 : chore: update GitHub Actions workflow to use latest action versions and improve permissions
- 2026-04-26 : Update call-to-action links to schedule a call via Cal.com across multiple pages
- 2026-04-26 : chore(sitemap): update lastmod [skip ci]
- 2026-04-26 : feat: add scripts for monitoring and reporting Core Web Vitals, Google indexing, last modified dates, and uptime checks
- 2026-04-25 : chore(blog): rebuild articles [skip ci]
- 2026-04-25 : Refactor code structure for improved readability and maintainability
- 2026-04-21 : fix: enhance phone input validation and improve form submission handling
- 2026-04-21 : feat: add hero badge to affiliate page for enhanced visibility
- 2026-04-21 : fix: remove redundant hero badge from affiliate page for cleaner design
- 2026-04-21 : fix: update image source for about page to improve loading performance
- 2026-04-21 : chore(blog): rebuild articles [skip ci]
- … et 29 autre(s) commit(s) ce mois-là (`git log` pour le détail).
