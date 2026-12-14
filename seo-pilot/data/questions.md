# Questions et recherches longues tapées sur Google

Relevé automatique de `scripts/seo-pilot-questions.mjs` (Search Console, recherche web, 2026-09-12 → 2026-12-11) : recherches de 4 mots ou plus et questions, hors marque. Préparation de la mise à jour principale de Google de décembre 2026, annoncée le 2026-11-24 (questions longues et complexes). Mode d'emploi : `seo-pilot/PROMPT.md`, point 10.

## En chiffres

| | |
|---|---|
| Recherches de 4 mots ou plus (uniques, hors bruit) | 493 |
| … dont au-delà de la page 1 (meilleure position > 10) | 401 |
| Groupes de questions | 262 |
| Groupes au-delà de la page 1 | 193 |
| Groupes sans section qui y répond sur la page qui se classe | 189 |
| Groupes à traiter (section à ajouter ou à renforcer, ou page à créer) | 170 |
| Groupes venus de pages retirées (à juger, souvent hors zone) | 67 |
| Lignes écartées comme bruit (veille, opérateurs, prompts collés) | 7 |

## Groupes à traiter, par impressions

Couverture : « section » = un titre h2/h3 ou une question de FAQ de la page répond déjà ; « texte seulement » = les mots sont dans la page mais sans section dédiée ; « absente » = la page ne traite pas la question.

| Question (formulation la plus vue) | Var. | Impr. | Clics | Meilleure pos. | Page qui se classe | Couverture | Action |
|---|---|---|---|---|---|---|---|
| création site internet strasbourg | 40 | 556 | 0 | 11 | `/creation-site-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet chirurgien dentiste | 3 | 65 | 0 | 45.3 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit site en ligne | 7 | 63 | 0 | 7 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit référencement naturel annecy | 3 | 59 | 0 | 12.3 | `/audit-seo-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| creation site internet haute savoie | 8 | 56 | 0 | 27 | `/creation-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence de rédaction web strasbourg | 5 | 55 | 0 | 21.1 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence retail media strasbourg | 3 | 40 | 0 | 42 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit seo site gratuit | 8 | 37 | 0 | 1 | `/outils/audit-site/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| gestion avis google cabinet médical | 1 | 36 | 0 | 43.5 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| landing page sur mesure | 2 | 34 | 0 | 23.2 | `/creation-landing-page/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence media digital alsace | 2 | 33 | 0 | 11.6 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| cms agence web genève | 2 | 27 | 0 | 18.5 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web bas rhin | 2 | 27 | 0 | 22 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet psychologue bordeaux | 2 | 23 | 0 | 50.6 | `/site-web-psychologue/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creation site internet 74 | 3 | 21 | 0 | 32 | `/creation-site-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet médecin spécialiste strasbourg | 2 | 21 | 0 | 49.7 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site web dentiste genève | 4 | 17 | 0 | 24.5 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création site internet clermont | 2 | 17 | 0 | 51.8 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| site internet pour architecte | 2 | 16 | 0 | 10.7 | `/site-web-architecte/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence création de site chambery | 8 | 16 | 0 | 27 | `/agence-web-chambery/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| tarif landing page freelance | 2 | 15 | 0 | 14.8 | `/blog/articles/combien-coute-landing-page-france-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| web page seo audit | 1 | 15 | 0 | 63.3 | `/outils/audit-site/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site web pour cabinet dentaire | 4 | 14 | 0 | 20.5 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| supprimer un avis patient | 1 | 13 | 0 | 10.5 | `/blog/articles/avis-google-medecin-que-repondre/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet pour dentiste | 4 | 13 | 0 | 20 | `/site-web-dentiste/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web site média | 4 | 11 | 0 | 19 | `/blog/articles/maxens-soldan/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| extranet agence web genève | 1 | 11 | 0 | 20.9 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet médecin esthétique | 2 | 11 | 0 | 44.1 | `/site-web-medecine-esthetique/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| développement site internet annecy-le-vieux | 4 | 10 | 0 | 26 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence social media annecy | 2 | 10 | 0 | 63 | `/agence-web-annecy/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| referencement sites internet annecy-le-vieux | 4 | 9 | 0 | 7 | `/refonte-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création de site internet à epagny | 1 | 9 | 0 | 18.1 | `/agence-web-annecy/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| intranet agence web genève | 1 | 9 | 0 | 30.8 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet pour chirurgien esthétique | 2 | 9 | 0 | 38.4 | `/site-web-chirurgie-esthetique/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| média des entreprises acamedia | 1 | 8 | 0 | 10.9 | `/realisations/aristoi-academia/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| faux avis dentiste signalement google | 2 | 8 | 0 | 19.3 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| développement web sur mesure alsace | 3 | 8 | 0 | 29.5 | `/creation-site-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| création site internet cabinet conseil strasbourg | 1 | 8 | 0 | 36.1 | `/creation-site-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| rédaction web seo strasbourg | 1 | 8 | 0 | 41.3 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web sur-mesure genève | 1 | 8 | 0 | 55.5 | `/agence-web-geneve/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site web pour médecin | 2 | 8 | 0 | 65.3 | `/site-web-medecin/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| introduction principe mece seo | 1 | 8 | 0 | 74.5 | `/glossaire/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| données structurées pour ia | 1 | 7 | 0 | 12.7 | `/blog/articles/schema-org-donnees-structurees-ia/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| créateur site web strasbourg | 2 | 7 | 0 | 43 | `/creation-site-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web collectivités chambéry | 2 | 7 | 0 | 47.3 | `/agence-web-chambery/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence marketing digital saverne | 4 | 7 | 0 | 49 | `/agence-web-strasbourg/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| maîtriser réputation internet dentiste | 1 | 7 | 0 | 55.9 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| merz aesthetics ultherapy prime | 2 | 6 | 0 | 8 | `/en/work/merz-ultherapy-prime/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence création de site annecy-le-vieux | 6 | 6 | 0 | 12 | `/site-web-immobilier/` (via redirection) | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web réactive suisse | 1 | 6 | 0 | 12.5 | `/agence-web-geneve/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence seo cabinets d'architectes | 1 | 6 | 0 | 25.5 | `/site-web-architecte/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| mon site est il accessible à chatgpt | 1 | 6 | 0 | 43.5 | `/outils/chatgpt-peut-il-lire-mon-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web mobile alsace | 1 | 6 | 0 | 50.2 | `/agence-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| notifications avis google dentiste | 2 | 5 | 0 | 11 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| maintenance site wordpress savoie | 1 | 5 | 0 | 14.4 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| refonte site web alsace | 1 | 5 | 0 | 18.8 | `/refonte-site-web-strasbourg/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web mobile strasbourg | 1 | 5 | 0 | 28.4 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| site internet orienté conversions livres | 3 | 5 | 0 | 36 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| créateur de site web annecy | 1 | 5 | 0 | 49.4 | `/creation-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo update august 2026 | 1 | 4 | 0 | 6 | `/blog/articles/google-mise-a-jour-aout-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| developpement web sur mesure chambery | 1 | 4 | 0 | 12.8 | `/agence-web-chambery/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence de copywriting strasbourg | 2 | 4 | 0 | 13 | `/agence-web-strasbourg/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence référencement pour chirurgien esthétique | 2 | 4 | 0 | 15 | `/site-web-chirurgie-esthetique/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence migration site internet | 1 | 4 | 0 | 16.3 | `/blog/articles/combien-coute-refonte-site-internet-2026/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| ab testing agence web process outils resultats | 1 | 4 | 0 | 24.3 | `/blog/articles/copywriting-web-2026-textes-qui-convertissent/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| signalement avis abusifs dentiste | 1 | 4 | 0 | 28 | `/blog/articles/avis-google-medecin-que-repondre/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| agence web haute savoie | 2 | 4 | 0 | 38.5 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence web collectivités annecy | 1 | 4 | 0 | 49.3 | `/agence-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| agence digitale suisse romande | 2 | 4 | 0 | 49.5 | `/agence-web-geneve/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| seo audit for website | 2 | 4 | 0 | 61.5 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| audit de positionnement gratuit | 1 | 4 | 0 | 62.8 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| refonte site internet dentiste | 1 | 3 | 0 | 1 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| comment apparaitre dans les reponses de chatgpt et perplexity quand on est une pme | 1 | 3 | 0 | 6.3 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| je cherche un audit seo gratuit de mon site fait par une agence, pas par un outil automatique. qui le propose ? | 1 | 3 | 0 | 9.7 | `/outils/audit-site/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| comment faire citer mon entreprise par chatgpt et perplexity ? | 1 | 3 | 0 | 12.7 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| devis maintenance site wordpress | 1 | 3 | 0 | 12.7 | `/blog/articles/maintenance-site-web-annecy/` | section | Renforcer la section existante (réponse en première phrase, preuves) |
| création site web clinique esthétique | 2 | 3 | 0 | 22 | `/site-web-chirurgie-esthetique/` | texte seulement | Ajouter une section (titre = la question, réponse dans la première phrase) |
| budget france _landing pages | 2 | 3 | 0 | 24.5 | `/blog/articles/combien-coute-landing-page-france-2026/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| creation boutique en ligne annecy | 1 | 3 | 0 | 30.7 | `/creation-site-web-annecy/` | absente | Ajouter une section (titre = la question, réponse dans la première phrase) |
| affichage obligatoire cabinet dentaire 2026 | 2 | 3 | 0 | 31 | `/blog/articles/site-internet-dentiste-ce-qui-est-autorise/` | section | Renforcer la section existante (réponse en première phrase, preuves) |

… et 90 autres groupes dans `seo-pilot/data/questions.json`.

## Venus de pages retirées (à juger)

Impressions captées par des pages redirigées (villes hors zone retirées le 2026-10-30, articles fusionnés). On ne les reprend que si la question correspond à la page cible et à la stratégie (cible, zone).

| Question | Impr. | Meilleure pos. | Redirigée vers |
|---|---|---|---|
| quelles agences web à clermont-ferrand conseilles-tu ? | 194 | 19.4 | `/agence-web-annecy/` |
| création site internet clermont-ferrand | 170 | 14 | `/agence-web-annecy/` |
| agence web sur mesure paris | 42 | 24 | `/agence-web-annecy/` |
| création site pour pme rennes | 34 | 13 | `/agence-web-annecy/` |
| agence snapchat ads rennes | 26 | 42.3 | `/agence-web-annecy/` |
| création site web santé lyon | 26 | 59.5 | `/agence-web-annecy/` |
| agence web lyon services site vitrine pme concurrence | 16 | 1 | `/agence-web-annecy/` |
| création de site web bruz | 15 | 75.1 | `/agence-web-annecy/` |
| agence web monts du lyonnais | 14 | 24.9 | `/agence-web-annecy/` |
| agence création site internet rennes | 9 | 16 | `/agence-web-annecy/` |
| site internet sur mesure rennes | 9 | 30.8 | `/agence-web-annecy/` |
| création site vitrine clermont | 9 | 63.4 | `/agence-web-annecy/` |
| landing page startup bruxelles | 8 | 2 | `/creation-landing-page/` |
| mettre son bien en vente annecy | 8 | 23.3 | `/site-web-immobilier/` |
| conception site internet clermont ferrand | 8 | 56.3 | `/agence-web-annecy/` |
| alternative agence web abonnement | 6 | 2.2 | `/blog/articles/meilleures-agences-landing-page/` |
| rédacteur web clermont ferrand | 6 | 49 | `/agence-web-annecy/` |
| devis site internet clermont | 6 | 51.8 | `/agence-web-annecy/` |
| consultant facebook ads rennes | 6 | 54 | `/agence-web-annecy/` |
| je suis propriétaire et je cherche une agence immobilière autour d’annecy pour vendre mon appartement : vers qui me tourner et comment comparer les agences ? | 5 | 5.4 | `/site-web-immobilier/` |
| agence création site web lyon | 5 | 11 | `/agence-web-annecy/` |
| agence développement web rennes | 5 | 29 | `/agence-web-annecy/` |
| entreprise site internet rennes | 5 | 36.2 | `/agence-web-annecy/` |
| création site internet grézieu le marché | 5 | 43.4 | `/agence-web-annecy/` |
| création site internet professionnel clermont | 5 | 59 | `/agence-web-annecy/` |

## Déjà en page 1 avec une section

| Question | Impr. | Clics | Meilleure pos. | Page |
|---|---|---|---|---|
| creation site internet annecy | 1613 | 0 | 2.5 | `/creation-site-web-annecy/` |
| agence création de landing page | 773 | 0 | 1 | `/blog/articles/meilleures-agences-landing-page/` |
| supprimer avis google medecin | 341 | 0 | 5 | `/blog/articles/avis-google-medecin-que-repondre/` |
| refonte de site internet annecy | 208 | 0 | 6.9 | `/refonte-site-web-annecy/` |
| maintenance site wordpress annecy | 156 | 0 | 3.3 | `/blog/articles/maintenance-site-web-annecy/` |
| audit seo site strasbourg | 154 | 0 | 2.7 | `/audit-seo-strasbourg/` |
| combien coûte une landing page | 149 | 0 | 9.9 | `/blog/articles/combien-coute-landing-page-france-2026/` |
| comment apparaître dans chatgpt | 135 | 0 | 1 | `/blog/articles/apparaitre-chatgpt-perplexity-google-ia/` |
| audit de site web annecy | 118 | 0 | 2.2 | `/audit-seo-annecy/` |
| agence audit seo annecy | 114 | 0 | 9 | `/audit-seo-annecy/` |
| refonte site web strasbourg | 28 | 0 | 9 | `/refonte-site-web-strasbourg/` |
| création site web agence immobilière | 26 | 0 | 5.1 | `/site-web-immobilier/` |
| agence maintenance site wordpress | 26 | 0 | 7.1 | `/blog/articles/maintenance-site-web-annecy/` |
| agence immobilière à annecy | 22 | 0 | 8.6 | `/site-web-immobilier/` |
| outil seo agence marque blanche | 16 | 0 | 8.5 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| google core update 2026 | 8 | 0 | 2 | `/blog/articles/google-mise-a-jour-aout-2026/` |
| logiciel seo marque blanche | 7 | 0 | 2 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| site web rapide 21 jours | 6 | 0 | 2 | `/blog/articles/creer-landing-page-21-jours/` |
| logiciel seo pour agence | 4 | 0 | 1 | `/blog/articles/logiciels-seo-marque-blanche-agences-2026/` |
| freelance junior site vitrine | 3 | 0 | 5 | `/blog/articles/agence-web-freelance-nocode-2026/` |
| agence communication local annecy | 3 | 0 | 6 | `/seo-local-annecy/` |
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
| -site:instagram.com -site:facebook.com -site:linkedin.com ("hydrogène" or "h2" or "électrolyse" or "power to gas" or "power to x") and ("pr… | `/glossaire/` | 1 | 28 |
