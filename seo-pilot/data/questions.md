# Questions et recherches longues tapées sur Google

Relevé automatique de `scripts/seo-pilot-questions.mjs` (Search Console, recherche web, 2026-09-18 → 2026-12-17) : recherches de 4 mots ou plus et questions, hors marque. Préparation de la mise à jour principale de Google de décembre 2026, annoncée le 2026-11-24 (questions longues et complexes). Mode d'emploi : `seo-pilot/PROMPT.md`, point 10.

## En chiffres

| | |
|---|---|
| Recherches de 4 mots ou plus (uniques, hors bruit) | 511 |
| … dont au-delà de la page 1 (meilleure position > 10) | 420 |
| Groupes de questions | 272 |
| Groupes au-delà de la page 1 | 204 |
| Groupes sans section qui y répond sur la page qui se classe | 197 |
| Groupes à traiter (section à ajouter ou à renforcer, ou page à créer) | 184 |
| Groupes venus de pages retirées (à juger, souvent hors zone) | 62 |
| Lignes écartées comme bruit (veille, opérateurs, prompts collés) | 6 |

## Groupes à traiter, par impressions

Couverture : « section » = un titre h2/h3 ou une question de FAQ de la page répond déjà ; « texte seulement » = les mots sont dans la page mais sans section dédiée ; « absente » = la page ne traite pas la question.

| Question (formulation la plus vue) | Var. | Impr. | Clics | Meilleure pos. | Page qui se classe | Couverture | Action |
|---|---|---|---|---|---|---|---|
| création site internet strasbourg | 40 | 571 | 0 | 11 | `/creation-site-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet chirurgien dentiste | 3 | 85 | 0 | 44.7 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit site en ligne | 8 | 73 | 0 | 7 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit référencement naturel annecy | 3 | 59 | 0 | 12 | `/audit-seo-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence de rédaction web strasbourg | 5 | 59 | 0 | 21.1 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| creation site internet haute savoie | 8 | 56 | 0 | 27 | `/creation-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence retail media strasbourg | 3 | 47 | 0 | 47.8 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit seo site gratuit | 11 | 45 | 0 | 1 | `/outils/audit-site/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence media digital alsace | 3 | 44 | 0 | 11.6 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| gestion avis google cabinet médical | 1 | 44 | 0 | 46 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| landing page sur mesure | 2 | 37 | 0 | 23.9 | `/creation-landing-page/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site web cabinet dentaire | 4 | 33 | 0 | 20.5 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web bas rhin | 2 | 31 | 0 | 22 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creation site internet 74 | 3 | 29 | 0 | 52.6 | `/creation-site-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| cms agence web genève | 2 | 27 | 0 | 20 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site internet psychologue bordeaux | 2 | 27 | 0 | 48.5 | `/site-web-psychologue/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour dentiste | 4 | 26 | 0 | 20 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site internet médecin spécialiste strasbourg | 3 | 21 | 0 | 52 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour chirurgien esthétique | 2 | 19 | 0 | 31.2 | `/site-web-chirurgie-esthetique/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence référencement pour chirurgien esthétique | 3 | 17 | 0 | 14.3 | `/site-web-chirurgie-esthetique/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site web dentiste genève | 4 | 17 | 0 | 24.5 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet médecin esthétique | 2 | 17 | 0 | 40.4 | `/site-web-medecine-esthetique/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence social media annecy | 3 | 17 | 0 | 51 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création site internet clermont | 2 | 17 | 0 | 51.8 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour architecte | 2 | 16 | 0 | 10.7 | `/site-web-architecte/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence création de site chambery | 8 | 16 | 0 | 27 | `/agence-web-chambery/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web mobile alsace | 1 | 15 | 0 | 44.6 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| web page seo audit | 1 | 15 | 0 | 63.3 | `/outils/audit-site/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site web pour médecin | 2 | 14 | 0 | 67.4 | `/site-web-medecin/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| supprimer un avis patient | 1 | 13 | 0 | 10.5 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| tarif landing page freelance | 2 | 13 | 0 | 17.2 | `/blog/articles/combien-coute-landing-page-france-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web sur-mesure genève | 1 | 13 | 0 | 45.2 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création de site internet à epagny | 1 | 12 | 0 | 18.3 | `/agence-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web site média | 4 | 11 | 0 | 19 | `/blog/articles/maxens-soldan/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| développement site internet annecy-le-vieux | 5 | 11 | 0 | 26 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| referencement sites internet annecy-le-vieux | 4 | 10 | 0 | 7 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet cabinet conseil strasbourg | 1 | 10 | 0 | 36 | `/creation-site-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence marketing digital saverne | 5 | 10 | 0 | 49 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| média des entreprises acamedia | 1 | 8 | 0 | 10.9 | `/realisations/aristoi-academia/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| faux avis dentiste signalement google | 2 | 8 | 0 | 19.3 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| développement web sur mesure alsace | 3 | 8 | 0 | 29.5 | `/creation-site-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| créateur site web strasbourg | 2 | 8 | 0 | 34.3 | `/creation-site-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| rédaction web seo strasbourg | 1 | 8 | 0 | 41.3 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| introduction principe mece seo | 1 | 8 | 0 | 74.5 | `/glossaire/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| données structurées pour ia | 1 | 7 | 0 | 12.7 | `/blog/articles/schema-org-donnees-structurees-ia/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web mobile strasbourg | 1 | 7 | 0 | 32.9 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web collectivités chambéry | 2 | 7 | 0 | 47.3 | `/agence-web-chambery/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| maîtriser réputation internet dentiste | 1 | 7 | 0 | 55.9 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour cabinet architecture | 1 | 7 | 0 | 57.9 | `/site-web-architecte/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| merz aesthetics ultherapy prime | 2 | 6 | 0 | 8 | `/en/work/merz-ultherapy-prime/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création de site annecy-le-vieux | 6 | 6 | 0 | 12 | `/site-web-immobilier/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence seo cabinets d'architectes | 1 | 6 | 0 | 25.5 | `/site-web-architecte/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| notifications avis google dentiste | 2 | 6 | 0 | 30.3 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| extranet agence web genève | 1 | 6 | 0 | 41.5 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| mon site est il accessible à chatgpt | 1 | 6 | 0 | 43.5 | `/outils/chatgpt-peut-il-lire-mon-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| intranet agence web genève | 1 | 6 | 0 | 49.8 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site web clinique esthétique | 2 | 5 | 0 | 24 | `/site-web-chirurgie-esthetique/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet orienté conversions livres | 3 | 5 | 0 | 36 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| créateur de site web annecy | 1 | 5 | 0 | 49.4 | `/creation-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit de positionnement gratuit | 1 | 5 | 0 | 57.6 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| comment apparaitre dans les reponses de chatgpt et perplexity quand on est une pme | 1 | 4 | 0 | 5.3 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo update august 2026 | 1 | 4 | 0 | 6 | `/blog/articles/google-mise-a-jour-aout-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| developpement web sur mesure chambery | 1 | 4 | 0 | 12.8 | `/agence-web-chambery/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence de copywriting strasbourg | 2 | 4 | 0 | 13 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| maintenance site wordpress savoie | 1 | 4 | 0 | 13.5 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence migration site internet | 1 | 4 | 0 | 16.3 | `/blog/articles/combien-coute-refonte-site-internet-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| ab testing agence web process outils resultats | 1 | 4 | 0 | 24.3 | `/blog/articles/copywriting-web-2026-textes-qui-convertissent/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| budget france _landing pages | 2 | 4 | 0 | 24.5 | `/blog/articles/combien-coute-landing-page-france-2026/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| signalement avis abusifs dentiste | 1 | 4 | 0 | 28 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web haute savoie | 2 | 4 | 0 | 38.5 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web collectivités annecy | 1 | 4 | 0 | 49.3 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence digitale suisse romande | 2 | 4 | 0 | 49.5 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo audit for website | 2 | 4 | 0 | 61.5 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| refonte site internet dentiste | 1 | 3 | 0 | 1 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| landing page software cost | 1 | 3 | 0 | 6.3 | `/blog/articles/combien-coute-landing-page-france-2026/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| rapport seo en ligne | 2 | 3 | 0 | 9 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| je cherche un audit seo gratuit de mon site fait par une agence, pas par un outil automatique. qui le propose ? | 1 | 3 | 0 | 9.7 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| comment faire citer mon entreprise par chatgpt et perplexity ? | 1 | 3 | 0 | 12.7 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| devis maintenance site wordpress | 1 | 3 | 0 | 12.7 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| créer un site internet de dermatologue | 1 | 3 | 0 | 15 | `/site-web-dermatologue/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |

… et 104 autres groupes dans `seo-pilot/data/questions.json`.

## Venus de pages retirées (à juger)

Impressions captées par des pages redirigées (villes hors zone retirées le 2026-10-30, articles fusionnés). On ne les reprend que si la question correspond à la page cible et à la stratégie (cible, zone).

| Question | Impr. | Meilleure pos. | Redirigée vers |
|---|---|---|---|
| quelles agences web à clermont-ferrand conseilles-tu ? | 194 | 19.4 | `/agence-web-annecy/` |
| création site internet clermont-ferrand | 170 | 14 | `/agence-web-annecy/` |
| agence web sur mesure paris | 42 | 24 | `/agence-web-annecy/` |
| création site pour pme rennes | 34 | 13 | `/agence-web-annecy/` |
| agence snapchat ads rennes | 22 | 41.7 | `/agence-web-annecy/` |
| création site web santé lyon | 18 | 58.8 | `/agence-web-annecy/` |
| création de site web bruz | 15 | 75.1 | `/agence-web-annecy/` |
| agence web lyon services site vitrine pme concurrence | 11 | 1 | `/agence-web-annecy/` |
| agence web monts du lyonnais | 11 | 17.1 | `/agence-web-annecy/` |
| agence création site internet rennes | 9 | 16 | `/agence-web-annecy/` |
| site internet sur mesure rennes | 9 | 30.8 | `/agence-web-annecy/` |
| création site vitrine clermont | 9 | 63.4 | `/agence-web-annecy/` |
| conception site internet clermont ferrand | 8 | 56.3 | `/agence-web-annecy/` |
| alternative agence web abonnement | 6 | 2.2 | `/blog/articles/meilleures-agences-landing-page/` |
| mettre son bien en vente annecy | 6 | 22.5 | `/site-web-immobilier/` |
| rédacteur web clermont ferrand | 6 | 49 | `/agence-web-annecy/` |
| devis site internet clermont | 6 | 51.8 | `/agence-web-annecy/` |
| consultant facebook ads rennes | 6 | 54 | `/agence-web-annecy/` |
| agence création site web lyon | 5 | 11 | `/agence-web-annecy/` |
| agence développement web rennes | 5 | 29 | `/agence-web-annecy/` |
| entreprise site internet rennes | 5 | 36.2 | `/agence-web-annecy/` |
| création site internet grézieu le marché | 5 | 43.4 | `/agence-web-annecy/` |
| création site internet professionnel clermont | 5 | 59 | `/agence-web-annecy/` |
| landing page startup bruxelles | 4 | 2 | `/creation-landing-page/` |
| quelle clinique vétérinaire accepte de nouveaux clients ? | 4 | 5.3 | `/site-web-artisan/` |

## Déjà en page 1 avec une section

| Question | Impr. | Clics | Meilleure pos. | Page |
|---|---|---|---|---|
| creation site internet annecy | 1808 | 0 | 2.5 | `/creation-site-web-annecy/` |
| agence création de landing page | 852 | 0 | 1 | `/blog/articles/meilleures-agences-landing-page/` |
| supprimer avis google medecin | 387 | 0 | 5 | `/blog/articles/avis-google-medecin-que-repondre/` |
| refonte de site internet annecy | 218 | 0 | 7.1 | `/refonte-site-web-annecy/` |
| audit seo site strasbourg | 177 | 0 | 2.7 | `/audit-seo-strasbourg/` |
| maintenance site wordpress annecy | 159 | 0 | 3.6 | `/blog/articles/maintenance-site-web-annecy/` |
| combien coûte une landing page | 150 | 0 | 9.9 | `/blog/articles/combien-coute-landing-page-france-2026/` |
| comment apparaître dans chatgpt | 129 | 0 | 1 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` |
| audit de site annecy | 122 | 0 | 2.2 | `/audit-seo-annecy/` |
| agence audit seo annecy | 109 | 0 | 9 | `/audit-seo-annecy/` |
| création site web agence immobilière | 28 | 0 | 5.1 | `/site-web-immobilier/` |
| agence maintenance site wordpress | 26 | 0 | 7.1 | `/blog/articles/maintenance-site-web-annecy/` |
| refonte site web strasbourg | 26 | 0 | 9 | `/refonte-site-web-strasbourg/` |
| agence immobilière à annecy | 23 | 0 | 8.6 | `/site-web-immobilier/` |
| outil seo agence marque blanche | 16 | 0 | 8.5 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| google core update 2026 | 8 | 0 | 2 | `/blog/articles/google-mise-a-jour-aout-2026/` |
| site web rapide 21 jours | 7 | 0 | 2 | `/blog/articles/creer-landing-page-21-jours/` |
| logiciel seo marque blanche | 7 | 0 | 2 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| logiciel seo pour agence | 4 | 0 | 1 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| agence communication local annecy | 3 | 0 | 6 | `/seo-local-annecy/` |
| freelance junior site vitrine | 2 | 0 | 5 | `/blog/articles/agence-web-freelance-nocode-2026/` |
| marketing pour clinique esthétique | 1 | 0 | 1 | `/blog/articles/publicite-chirurgie-esthetique-decret-2026/` |
| audit référencement naturel ville-la-grand | 1 | 0 | 5 | `/audit-seo-annecy/` |
| comment savoir si mon site est cité par perplexity ? | 1 | 0 | 5 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` |
| outil de suivi core web vitals | 1 | 0 | 8 | `/blog/articles/core-web-vitals-guide-2026/` |
| schema org structured data | 1 | 0 | 9 | `/blog/articles/schema-org-donnees-structurees-ia/` |

## Bruit (ignoré)

| Requête | Page | Impr. | Position |
|---|---|---|---|
| my main motivations: wants the simplest path to get online and start earning - simplicity over features. motivated by speed, step-by-step g… | `/outils/chatgpt-peut-il-lire-mon-site/` | 3 | 2.7 |
| ("startup" or "start-up" or "jeune pousse") and ("identité" or "gestion des identités" or "gestion des accès" or "iam" or "zero trust") and… | `/site-web-architecte/` | 3 | 8.7 |
| ("ota" or "agence de voyages en ligne" or "distribution en ligne" or "plateforme de réservation" or "réservation en ligne") and ("partenari… | `/site-web-restaurant/` | 1 | 5 |
| "gouvernement fr avis" (inurl:blog or intitle:blog or "blog") -site:facebook.com -site:instagram.com -site:linkedin.com -site:twitter.com -… | `/blog/articles/site-internet-medecine-esthetique-ce-qui-est-autorise/` | 1 | 6 |
| ("ota" or "agence de voyages" or "tour-opérateur" or "distribution en ligne" or "réservation en ligne" or "plateforme de voyage") and ("par… | `/site-web-restaurant/` | 1 | 7 |
| ("startup" or "start-up" or "jeune pousse") and ("identité" or "gestion des identités" or "gestion des accès" or "iam" or "zero trust") and… | `/site-web-restaurant/` | 1 | 19 |
