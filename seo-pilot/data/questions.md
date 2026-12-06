# Questions et recherches longues tapées sur Google

Relevé automatique de `scripts/seo-pilot-questions.mjs` (Search Console, recherche web, 2026-09-04 → 2026-12-03) : recherches de 4 mots ou plus et questions, hors marque. Préparation de la mise à jour principale de Google de décembre 2026, annoncée le 2026-11-24 (questions longues et complexes). Mode d'emploi : `seo-pilot/PROMPT.md`, point 10.

## En chiffres

| | |
|---|---|
| Recherches de 4 mots ou plus (uniques, hors bruit) | 451 |
| … dont au-delà de la page 1 (meilleure position > 10) | 359 |
| Groupes de questions | 238 |
| Groupes au-delà de la page 1 | 171 |
| Groupes sans section qui y répond sur la page qui se classe | 168 |
| Groupes à traiter (section à ajouter ou à renforcer, ou page à créer) | 156 |
| Groupes venus de pages retirées (à juger, souvent hors zone) | 59 |
| Lignes écartées comme bruit (veille, opérateurs, prompts collés) | 8 |

## Groupes à traiter, par impressions

Couverture : « section » = un titre h2/h3 ou une question de FAQ de la page répond déjà ; « texte seulement » = les mots sont dans la page mais sans section dédiée ; « absente » = la page ne traite pas la question.

| Question (formulation la plus vue) | Var. | Impr. | Clics | Meilleure pos. | Page qui se classe | Couverture | Action |
|---|---|---|---|---|---|---|---|
| création site internet strasbourg | 39 | 512 | 0 | 11 | `/creation-site-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| audit référencement naturel annecy | 3 | 65 | 0 | 11.7 | `/audit-seo-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| creation site internet haute savoie | 7 | 55 | 0 | 38 | `/creation-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| audit site en ligne | 6 | 54 | 0 | 7 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence de rédaction web strasbourg | 5 | 54 | 0 | 21.1 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet chirurgien dentiste | 3 | 50 | 0 | 28 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence retail media strasbourg | 2 | 38 | 0 | 42 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit seo site gratuit | 8 | 36 | 0 | 1 | `/outils/audit-site/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| landing page sur mesure | 2 | 33 | 0 | 21.7 | `/creation-landing-page/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence media digital alsace | 2 | 31 | 0 | 11.6 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web bas rhin | 2 | 27 | 0 | 22 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| gestion avis google cabinet médical | 1 | 27 | 0 | 40 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| cms agence web genève | 1 | 25 | 0 | 17.9 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web collectivités annecy | 10 | 24 | 0 | 17 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| creation site internet 74 | 3 | 21 | 0 | 32 | `/creation-site-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet médecin spécialiste strasbourg | 2 | 21 | 0 | 49.7 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création site internet clermont | 2 | 17 | 0 | 51.8 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| web page seo audit | 1 | 15 | 0 | 63.3 | `/outils/audit-site/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence site web chambery | 8 | 14 | 0 | 11 | `/agence-web-chambery/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site web pour architecte | 2 | 14 | 0 | 15 | `/site-web-architecte/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site web dentiste genève | 3 | 14 | 0 | 42 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet psychologue bordeaux | 2 | 14 | 0 | 48.8 | `/site-web-psychologue/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| supprimer un avis patient | 1 | 13 | 0 | 10.5 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| tarif landing page freelance | 2 | 12 | 0 | 11.9 | `/blog/articles/combien-coute-landing-page-france-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| extranet agence web genève | 1 | 11 | 0 | 20.9 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création de site internet à epagny | 1 | 10 | 0 | 16.8 | `/agence-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web site média | 4 | 10 | 0 | 19 | `/blog/articles/maxens-soldan/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| referencement sites internet annecy-le-vieux | 4 | 9 | 0 | 7 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| refonte site web alsace | 1 | 9 | 0 | 18.7 | `/refonte-site-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| média des entreprises acamedia | 1 | 8 | 0 | 10.9 | `/realisations/aristoi-academia/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| développement site internet annecy-le-vieux | 2 | 8 | 0 | 26 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| créateur site web strasbourg | 3 | 8 | 0 | 37 | `/creation-site-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| rédaction web seo strasbourg | 1 | 8 | 0 | 41.3 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| introduction principe mece seo | 1 | 8 | 0 | 74.5 | `/glossaire/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| faux avis dentiste signalement google | 2 | 7 | 0 | 14.7 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| intranet agence web genève | 1 | 7 | 0 | 22.6 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence social media annecy | 2 | 7 | 0 | 63 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| merz aesthetics ultherapy prime | 2 | 6 | 0 | 8 | `/en/work/merz-ultherapy-prime/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création de site annecy-le-vieux | 6 | 6 | 0 | 12 | `/site-web-immobilier/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web réactive suisse | 1 | 6 | 0 | 12.5 | `/agence-web-geneve/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| maintenance site wordpress savoie | 1 | 6 | 0 | 13.3 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence seo cabinets d'architectes | 1 | 6 | 0 | 25.5 | `/site-web-architecte/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site web pour médecin | 1 | 6 | 0 | 65.3 | `/site-web-medecin/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence communication local annecy | 3 | 5 | 0 | 6 | `/seo-local-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web mobile strasbourg | 1 | 5 | 0 | 28.4 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site internet cabinet conseil strasbourg | 1 | 5 | 0 | 31.8 | `/creation-site-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| prestataire maintenance site internet | 1 | 5 | 0 | 33 | `/blog/articles/maintenance-site-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| maintenance site web avec support 24/7 | 1 | 5 | 0 | 46 | `/blog/articles/maintenance-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| créateur de site web annecy | 1 | 5 | 0 | 49.4 | `/creation-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo update august 2026 | 1 | 4 | 0 | 6 | `/blog/articles/google-mise-a-jour-aout-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| notifications avis google dentiste | 2 | 4 | 0 | 11 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| developpement web sur mesure chambery | 1 | 4 | 0 | 12.8 | `/agence-web-chambery/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence de copywriting strasbourg | 2 | 4 | 0 | 13 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence migration site internet | 1 | 4 | 0 | 16.3 | `/blog/articles/combien-coute-refonte-site-internet-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| ab testing agence web process outils resultats | 1 | 4 | 0 | 24.3 | `/blog/articles/copywriting-web-2026-textes-qui-convertissent/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web haute savoie | 2 | 4 | 0 | 38.5 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet orienté conversions livres | 2 | 4 | 0 | 40.7 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence digitale suisse romande | 2 | 4 | 0 | 49.5 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo audit for website | 2 | 4 | 0 | 61.5 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit de positionnement gratuit | 1 | 4 | 0 | 62.8 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet médecin esthétique | 1 | 4 | 0 | 63 | `/site-web-medecine-esthetique/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| refonte site internet dentiste | 1 | 3 | 0 | 1 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| devis maintenance site wordpress | 1 | 3 | 0 | 12.7 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| données structurées pour ia | 1 | 3 | 0 | 13 | `/blog/articles/schema-org-donnees-structurees-ia/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web cabinets dentaires | 2 | 3 | 0 | 20.5 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| signalement avis abusifs dentiste | 1 | 3 | 0 | 22.7 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| budget france _landing pages | 2 | 3 | 0 | 24.5 | `/blog/articles/combien-coute-landing-page-france-2026/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo startups tech belgique | 1 | 3 | 0 | 25.3 | `/blog/articles/creation-site-web-annecy-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creation boutique en ligne annecy | 1 | 3 | 0 | 30.7 | `/creation-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creer un site internet strasbourg | 1 | 3 | 0 | 32.7 | `/creation-site-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| prestataire création site web suisse | 1 | 3 | 0 | 33 | `/blog/articles/creation-site-web-annecy-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creation site web chambery | 2 | 3 | 0 | 33 | `/agence-web-chambery/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| maîtriser réputation internet dentiste | 1 | 3 | 0 | 37.7 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour cabinet architecture | 1 | 3 | 0 | 43.7 | `/site-web-architecte/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence marketing digital genève | 3 | 3 | 0 | 49 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| mon site est-il techniquement lisible et accessible pour l ia | 1 | 2 | 0 | 8.5 | `/outils/chatgpt-peut-il-lire-mon-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site web spécialiste dentaire | 1 | 2 | 0 | 8.5 | `/site-web-dentiste/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| je cherche un audit seo gratuit de mon site fait par une agence, pas par un outil automatique. qui le propose ? | 1 | 2 | 0 | 9 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour dentiste | 1 | 2 | 0 | 11 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| modération avis en ligne dentiste | 1 | 2 | 0 | 13 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |

… et 76 autres groupes dans `seo-pilot/data/questions.json`.

## Venus de pages retirées (à juger)

Impressions captées par des pages redirigées (villes hors zone retirées le 2026-10-30, articles fusionnés). On ne les reprend que si la question correspond à la page cible et à la stratégie (cible, zone).

| Question | Impr. | Meilleure pos. | Redirigée vers |
|---|---|---|---|
| quelles agences web à clermont-ferrand conseilles-tu ? | 194 | 19.4 | `/agence-web-annecy/` |
| création site internet clermont-ferrand | 170 | 14 | `/agence-web-annecy/` |
| création site web santé lyon | 44 | 61 | `/agence-web-annecy/` |
| agence web sur mesure paris | 42 | 24 | `/agence-web-annecy/` |
| création site pour pme rennes | 29 | 13 | `/agence-web-annecy/` |
| agence snapchat ads rennes | 28 | 43.4 | `/agence-web-annecy/` |
| création site web agence immobilière | 26 | 5.1 | `/site-web-immobilier/` |
| agence web monts du lyonnais | 25 | 27.2 | `/agence-web-annecy/` |
| agence web lyon services site vitrine pme concurrence | 21 | 1 | `/agence-web-annecy/` |
| agence site web rennes | 18 | 11 | `/agence-web-annecy/` |
| landing page startup bruxelles | 16 | 2 | `/creation-landing-page/` |
| création de site web bruz | 15 | 75.1 | `/agence-web-annecy/` |
| je suis propriétaire et je cherche une agence immobilière autour d’annecy pour vendre mon appartement : vers qui me tourner et comment comparer les agences ? | 13 | 4.3 | `/site-web-immobilier/` |
| top 10 agences landing page | 13 | 4.8 | `/blog/articles/meilleures-agences-landing-page/` |
| photographe portrait professionnel annecy | 13 | 27.2 | `/site-web-artisan/` |
| creation site web monts du lyonnais | 13 | 55 | `/agence-web-annecy/` |
| site internet sur mesure rennes | 9 | 30.8 | `/agence-web-annecy/` |
| création site vitrine clermont | 9 | 63.4 | `/agence-web-annecy/` |
| conception site internet clermont ferrand | 8 | 56.3 | `/agence-web-annecy/` |
| création site internet grézieu le marché | 7 | 47.7 | `/agence-web-annecy/` |
| alternative agence web abonnement | 6 | 2.2 | `/blog/articles/meilleures-agences-landing-page/` |
| mettre son bien en vente annecy | 6 | 22.8 | `/site-web-immobilier/` |
| rédacteur web clermont ferrand | 6 | 49 | `/agence-web-annecy/` |
| devis site internet clermont | 6 | 51.8 | `/agence-web-annecy/` |
| consultant facebook ads rennes | 6 | 54 | `/agence-web-annecy/` |

## Déjà en page 1 avec une section

| Question | Impr. | Clics | Meilleure pos. | Page |
|---|---|---|---|---|
| creation site internet annecy | 1386 | 0 | 2.5 | `/creation-site-web-annecy/` |
| agence création de landing page | 622 | 0 | 1 | `/blog/articles/meilleures-agences-landing-page/` |
| supprimer avis google medecin | 256 | 0 | 5 | `/blog/articles/avis-google-medecin-que-repondre/` |
| refonte de site internet annecy | 208 | 0 | 6.9 | `/refonte-site-web-annecy/` |
| maintenance site wordpress annecy | 176 | 1 | 3.2 | `/blog/articles/maintenance-site-web-annecy/` |
| comment apparaître dans chatgpt | 141 | 0 | 3.6 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` |
| combien coûte une landing page | 136 | 0 | 9.8 | `/blog/articles/combien-coute-landing-page-france-2026/` |
| audit seo site strasbourg | 129 | 0 | 2.9 | `/audit-seo-strasbourg/` |
| audit de site web annecy | 121 | 1 | 2.2 | `/audit-seo-annecy/` |
| agence audit seo annecy | 110 | 0 | 9 | `/audit-seo-annecy/` |
| agence maintenance site wordpress | 29 | 0 | 7 | `/blog/articles/maintenance-site-web-annecy/` |
| refonte site web strasbourg | 27 | 0 | 6 | `/refonte-site-web-strasbourg/` |
| outil seo agence marque blanche | 16 | 0 | 8.5 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| google core update 2026 | 8 | 0 | 2 | `/blog/articles/google-mise-a-jour-aout-2026/` |
| logiciel seo marque blanche | 7 | 0 | 2 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| logiciel seo pour agence | 4 | 0 | 1 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| maillage interne c'est quoi | 3 | 0 | 4.3 | `/blog/articles/maillage-interne-guide-seo/` |
| freelance junior site vitrine | 3 | 0 | 5 | `/blog/articles/agence-web-freelance-nocode-2026/` |
| site web rapide 21 jours | 1 | 0 | 2 | `/creation-site-web-annecy/` |
| audit référencement naturel ville-la-grand | 1 | 0 | 5 | `/audit-seo-annecy/` |
| comment savoir si mon site est cité par perplexity ? | 1 | 0 | 5 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` |
| outil de suivi core web vitals | 1 | 0 | 8 | `/blog/articles/core-web-vitals-guide-2026/` |
| schema org structured data | 1 | 0 | 9 | `/blog/articles/schema-org-donnees-structurees-ia/` |

## Bruit (ignoré)

| Requête | Page | Impr. | Position |
|---|---|---|---|
| ("startup" or "start-up" or "jeune pousse") and ("identité" or "gestion des identités" or "gestion des accès" or "iam" or "zero trust") and… | `/site-web-architecte/` | 3 | 8.7 |
| my main motivations: wants the simplest path to get online and start earning - simplicity over features. motivated by speed, step-by-step g… | `/outils/chatgpt-peut-il-lire-mon-site/` | 1 | 2 |
| ("ota" or "agence de voyages en ligne" or "distribution en ligne" or "plateforme de réservation" or "réservation en ligne") and ("partenari… | `/site-web-restaurant/` | 1 | 5 |
| "gouvernement fr avis" (inurl:blog or intitle:blog or "blog") -site:facebook.com -site:instagram.com -site:linkedin.com -site:twitter.com -… | `/blog/articles/site-internet-medecine-esthetique-ce-qui-est-autorise/` | 1 | 6 |
| ("ota" or "agence de voyages" or "tour-opérateur" or "distribution en ligne" or "réservation en ligne" or "plateforme de voyage") and ("par… | `/site-web-restaurant/` | 1 | 7 |
| ("startup" or "start-up" or "jeune pousse") and ("identité" or "gestion des identités" or "gestion des accès" or "iam" or "zero trust") and… | `/site-web-restaurant/` | 1 | 19 |
| (energie or generateur or pile or combustible or energie or renouvelable or photovoltaique or recuperation or distribution or stockage or c… | `/agence-web-annecy/` | 1 | 20 |
| -site:instagram.com -site:facebook.com -site:linkedin.com ("hydrogène" or "h2" or "électrolyse" or "power to gas" or "power to x") and ("pr… | `/glossaire/` | 1 | 28 |
