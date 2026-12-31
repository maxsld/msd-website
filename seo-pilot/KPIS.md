# Objectifs et KPI de l'agence SEO

Le chef de projet est responsable de ces objectifs. Chaque lundi, il compare les chiffres aux objectifs, identifie l'écart le plus coûteux et oriente le travail de l'équipe pour le combler. Ce fichier ne change que sur décision de Maxens.

## L'objectif business

**Des clients signés grâce à Google, chaque mois** :

| Niveau | Clients par mois venus du référencement |
|---|---|
| Minimum | 1 |
| Normal | 2 |
| Parfait | 3 |

Échéance : rythme atteint au plus tard à fin octobre 2027, avec un premier client venu de Google avant fin avril 2027.

Les clients viennent de deux sources qui se complètent : les recherches **nationales et de niche** (landing page, santé esthétique), portées par le contenu, et le **local** (Annecy, la carte Google), porté par la fiche Google et les avis.

## Du client au clic : ce qu'il faut produire

Hypothèses de départ, à recaler tous les trimestres avec les vrais chiffres :
- **1 lead sur 4 devient client** (lead = formulaire ou rendez-vous confirmé) ;
- **2 % des visites venues de Google deviennent un lead**, objectif 3 % grâce au travail sur la conversion.

| Niveau | Clients / mois | Leads Google / mois | Clics Google / mois à 2 % | à 3 % |
|---|---|---|---|---|
| Minimum | 1 | 4 | 200 | 135 |
| Normal | 2 | 8 | 400 | 270 |
| Parfait | 3 | 12 | 600 | 400 |

Deux leviers multiplient le résultat : **plus de clics** (positions et taux de clic) et **un meilleur taux de conversion** (les visites qui deviennent des demandes). Passer de 2 à 3 % de conversion fait gagner autant que 50 % de trafic en plus, et c'est beaucoup plus rapide à obtenir.

**Point de départ (octobre 2026, 28 jours)** : 52 clics Google, dont 3 hors marque ; 24 visites Google vues par GA4 ; 4 intentions et 0 lead confirmé. Sur 90 jours : 1 lead venu de Google.

## Sources des chiffres

- **Panel de visiteurs simulés** (`seo-pilot/data/panel.md`) : **ce n'est pas une source de chiffres**. Il donne des objections et des hypothèses, jamais un taux. Il ne compte dans aucun indicateur de ce fichier.
- **Canaux** (Google, IA, LinkedIn, direct) : section « Visites et demandes par canal » de `seo-pilot/data/latest.md` (GA4, minimums), et source déclarée dans Cal.com (donnée par Maxens ; plus de bilan automatique depuis la suppression de l'équipe commerciale le 2026-12-31), qui fait foi pour les réservations.

- **Clics et positions** : Search Console, complète (`seo-pilot/data/latest.md`).
- **Leads et intentions** : GA4. Ce ne sont que des minimums : GA4 ne voit que les visiteurs qui acceptent les cookies, environ la moitié d'après la comparaison avec la Search Console. On estime les leads réels à environ 2 fois les leads GA4.
- **Comportement sur les pages** : Microsoft Clarity (`seo-pilot/data/clarity.md`) : défilement, temps actif, clics morts et de rage, retours rapides. Il explique le maillon « visites → intentions ». Même limite que GA4 : seuls les visiteurs qui acceptent les cookies.
- **Clients signés** : seul Maxens les connaît. Ils sont notés dans `seo-pilot/clients.md` (Maxens le dit en session et ils y sont ajoutés). Sans information, le chef estime : leads réels ÷ 4.

## KPI de chaque semaine (le travail de l'équipe)

| KPI | Objectif minimum |
|---|---|
| Article publié | 1 les 1er et 3e lundis du mois, sur la santé (sauf lundi de 3 corrections lourdes) |
| Pages améliorées | 1 à 3, choisies sur le plus gros écart |
| Bilans à 21 jours | 100 % faits, décision prise (garder, corriger, annuler) |
| Contrôles (`seo:check`, relecteur) | 100 % passés, aucune règle enfreinte |
| Clics, impressions et requêtes en top 10 sur 28 jours glissants | en hausse ou stables par rapport à la semaine précédente |

## KPI de production cumulée (ce que l'équipe doit avoir livré)

Objectifs fixés par Maxens le 2026-11-04, comptés depuis le 9 novembre 2026 (premier passage de l'équipe à 9 agents). Le chef les vérifie le 1er lundi du mois dans le journal : un retard de production se rattrape avant d'expliquer un retard de résultats. « Changements » : pages modifiées et notées dans le journal, articles non compris.

| Échéance | Articles | Changements de pages | Tests de conversion | Bilans à 21 jours rendus | Audits (technique, accessibilité) | Scores de citations IA | Ce qui doit aussi être vrai |
|---|---|---|---|---|---|---|---|
| **1 semaine** (16 nov. 2026) | 0 | 1 à 3 | 1 diagnostic | — | — | — | Premier rapport Telegram envoyé avec un « À toi » |
| **1 mois** (7 déc. 2026) | 2 | 6 à 10 | 1 à 2 | — | 1 + 1 | 1 (si le relevé est fait) | Premier lot de corrections d'accessibilité HTML en ligne |
| **2 mois** (4 janv. 2027) | 4 | 15 à 20 | 2 à 3 | tous ceux dus | 2 + 2 | 2 | Premier conflit de cannibalisation réglé |
| **3 mois** (1er févr. 2027) | 6 | 25 à 35 | 3 à 5 | tous ceux dus | 3 + 3 | 3 | Bilan trimestriel écrit, hypothèses de conversion recalées ; erreurs d'accessibilité « bloquantes » côté HTML à zéro |
| **6 mois** (3 mai 2027) | 12 | 50 à 60 | 6 à 10 | tous ceux dus | 6 + 6 | 6, avec une tendance | Jalons de mars (études de cas chiffrées) et d'avril (pages en position 4 à 15) livrés |
| **1 an** (1er nov. 2027) | 24 | 100 à 120 | 12 à 20 | tous ceux dus | 12 + 12 | 12 | Plan de l'année 2 écrit à partir de ce qui a marché |

Ces volumes sont des plafonds réalistes, pas des quotas à remplir : une semaine sans changement pertinent reste une bonne décision. Mais un écart de plus de 30 % sous le bas de la fourchette doit être expliqué dans le bilan du mois (pas assez de données, bilans en « prolonger », pages bloquées par la règle des 21 jours…).

**Résultats attendus aux mêmes échéances**, en complément des tableaux mensuels ci-dessous (28 jours glissants) :

| Échéance | Clics Google | dont hors marque | Leads Google réels estimés / mois | Premier client via Google |
|---|---|---|---|---|
| 1 mois | 60 à 90 | 5 à 15 | 0 à 1 | — |
| 2 mois | 65 à 100 | 10 à 30 | 0 à 1 | possible |
| 3 mois | 80 à 150 | 20 à 60 | 0 à 2 | environ 25 % de chances |
| 6 mois | 150 à 300 | 80 à 200 | 2 à 5 | environ 55 % de chances |
| 1 an | 250 à 600 | 180 à 500 | 4 à 10 | 1 à 2 clients par mois |

Le bas de chaque fourchette correspond au travail de l'équipe seule ; le haut suppose aussi les actions hors site de Maxens (avis Google réguliers, liens, fiche Google active). Les minimums des tableaux mensuels restent les seuils qui déclenchent un changement de plan.

## KPI de chaque mois (les résultats)

Valeurs sur 28 jours glissants, relevées le 1er lundi du mois. **Minimum** : en dessous, le chef change de plan. **Cible** : le rythme qui mène au niveau « normal ».

| Mois | Clics Google (min / cible) | dont hors marque (min / cible) | Leads Google réels estimés (min / cible) | Articles publiés |
|---|---|---|---|---|
| Déc. 2026 | 55 / 70 | 5 / 10 | 0 / 1 | 2 |
| Janv. 2027 | 65 / 90 | 10 / 25 | 0 / 1 | 2 |
| Févr. 2027 | 80 / 110 | 20 / 40 | 1 / 2 | 2 |
| Mars 2027 | 95 / 135 | 30 / 60 | 1 / 2 | 2 |
| Avr. 2027 | 110 / 165 | 40 / 80 | 1 / 3 | 2 |
| Mai 2027 | 130 / 200 | 55 / 110 | 2 / 4 | 2 |
| Juin 2027 | 150 / 235 | 70 / 140 | 2 / 5 | 2 |
| Juil. 2027 | 165 / 270 | 85 / 170 | 3 / 5 | 2 |
| Août 2027 | 175 / 300 | 95 / 200 | 3 / 6 | 2 |
| Sept. 2027 | 190 / 340 | 110 / 230 | 3 / 7 | 2 |
| Oct. 2027 | 200 / 400 | 125 / 270 | 4 / 8 | 2 |

### Visibilité Google (Search Console, 28 jours glissants, min / cible)

Point de départ (octobre 2026) : 5 299 impressions, 362 requêtes où le site apparaît, 87 en top 10, 19 en top 3, taux de clic 1 %.

| Mois | Impressions | Requêtes où le site apparaît | Requêtes en top 10 | Requêtes en top 3 |
|---|---|---|---|---|
| Déc. 2026 | 5 500 / 6 500 | 380 / 420 | 90 / 100 | 20 / 24 |
| Janv. 2027 | 6 000 / 7 500 | 400 / 460 | 95 / 110 | 21 / 27 |
| Févr. 2027 | 6 500 / 8 500 | 420 / 500 | 100 / 120 | 22 / 30 |
| Mars 2027 | 7 000 / 9 500 | 450 / 550 | 105 / 130 | 24 / 33 |
| Avr. 2027 | 7 500 / 10 500 | 480 / 600 | 110 / 140 | 25 / 37 |
| Mai 2027 | 8 500 / 12 000 | 510 / 650 | 115 / 150 | 27 / 41 |
| Juin 2027 | 9 500 / 13 500 | 540 / 700 | 120 / 160 | 28 / 45 |
| Juil. 2027 | 10 000 / 15 000 | 560 / 740 | 125 / 170 | 30 / 49 |
| Août 2027 | 10 500 / 16 000 | 580 / 780 | 130 / 180 | 31 / 52 |
| Sept. 2027 | 11 500 / 18 000 | 600 / 840 | 135 / 190 | 33 / 56 |
| Oct. 2027 | 12 500 / 20 000 | 620 / 900 | 140 / 200 | 35 / 60 |

Comment chaque chiffre monte :
- **Impressions et requêtes** : chaque article et chaque section qui répond à une nouvelle question fait apparaître le site sur de nouvelles requêtes. C'est le travail du `responsable-editorial` et des réponses ajoutées aux pages.
- **Top 10 et top 3** : les pages déjà vues montent avec le contenu, les liens internes et l'autorité. C'est le travail du `redacteur-integrateur` et les actions hors site de Maxens.
- **Taux de clic** : titres et descriptions des pages déjà bien placées. Objectif ≥ 1,5 % en avril et ≥ 2 % en octobre.
- **Position moyenne** : suivie mais **pas pilotée**. Elle se dégrade mécaniquement quand le site apparaît sur beaucoup de nouvelles requêtes en page 2, ce qui est une bonne nouvelle. On pilote le nombre de requêtes en top 10 et en top 3 à la place.

Autres KPI mensuels :
- **Taux de conversion Google** (leads réels estimés ÷ clics) : ≥ 1,5 % dès février, ≥ 2 % en juin, ≥ 3 % en octobre.
- **Requêtes commerciales en top 10** (liste dans `STRATEGY.md`) : +1 par mois au minimum.
- **Avis Google** (action de Maxens, levier majeur du local et de la confiance) : **10 fin janvier, 15 fin avril, 20 fin octobre**, puis un avis par nouveau client livré. Uniquement de vrais clients, qui postent eux-mêmes : jamais d'avis achetés, échangés ou rédigés pour quelqu'un (illégal, et Google supprime les avis voire la fiche). Le chef le rappelle une fois par mois si on est en retard, avec la méthode de `seo-pilot/AVIS.md`.

## Indicateurs OpenSEO (décision de Maxens du 2026-12-12)

Maxens a pris OpenSEO Pro pour voir le référencement **monter semaine après semaine**, avant que les clics suivent. Ces indicateurs viennent des suivis programmés (lecture gratuite, `OUTILS.md`), relevés sur mobile. Ils ne remplacent pas les objectifs de clics, de leads et de clients ci-dessus : ils disent si on va dans le bon sens et où mettre l'effort. Une ligne dans le journal à chaque passage, avec l'évolution depuis la semaine précédente, et le détail dans l'audit mensuel (plus dans le rapport Telegram, raccourci sur décision de Maxens du 2026-12-31).

Point de départ : premiers relevés du 2026-12-12.

### Carte Google à Annecy (suivi local, 25 points espacés de 2 km autour du 6 rue Paul Guiton)

| Points où MSD Media apparaît | Départ | Fin janv. 2027 | Fin mars 2027 | Fin juin 2027 |
|---|---|---|---|---|
| « agence web annecy » | 1 / 25 | 5 | 10 | 15 |
| « agence seo annecy », « création site internet annecy », « création site web annecy » (chacune) | 1 / 25 | 4 | 8 | 12 |

Levier surtout hors site (avis, actualités de la fiche, annuaires, liens) : quand la carte stagne, « À toi » vise le levier qui manque, une action à la fois.

### Positions à Annecy (suivi « Annecy », 15 requêtes)

| | Départ | Fin janv. | Fin mars | Fin juin |
|---|---|---|---|---|
| Requêtes dans le top 10 | 4 (audit seo 2, landing page 2, référencement naturel 7, refonte 10) | 6 | 8 | 10 |
| Requêtes dans le top 3 | 2 | 3 | 4 | 5 |
| agence seo annecy | absente du top 50 | top 20 | top 10 | top 3 |
| création site internet annecy | 50 | top 30 | top 20 | top 10 |
| agence web annecy | absente du top 50 | top 50 | top 20 | top 10 |

### Positions en France (suivi « France », 19 requêtes)

| | Départ | Fin janv. | Fin mars | Fin juin |
|---|---|---|---|---|
| Requêtes dans le top 10 | 3 (marque, audit Strasbourg ×2) | 4 | 6 | 8 |
| Requêtes dans le top 20 | 6 | 8 | 10 | 12 |
| avis google médecin | 43 | top 20 | top 10 | top 10 |
| agence landing page | 15 | top 10 | top 5 | top 3 |
| combien coûte une landing page | 14 | top 10 | top 5 | top 5 |
| création landing page | absente du top 50 | top 50 | top 20 | top 10 |
| site internet médecin esthétique | absente du top 50 | top 50 | top 20 | top 10 |

Ambition de Maxens : **1re place partout**, Annecy d'abord, puis la France sur les landing pages et la santé esthétique (`STRATEGY.md`). Les cibles de fin juin sont une étape, pas le plafond : une requête atteinte passe à la cible suivante (top 3, puis 1re place).

### Liens, IA et santé technique

- **Domaines référents** : 100 au départ → 110 fin janvier, 120 fin mars, 135 fin juin (Siclem, leader de la carte à Annecy : 131).
- **Visibilité IA** (suivi de 10 questions × 5 moteurs : ChatGPT, Gemini, Perplexity, AI Overview, AI Mode). Départ (2026-12-12, 47 réponses) : MSD Media présent dans **7 réponses (15 %)**, sur **6 questions sur 10**, nommé dans 3 ; concurrents : Klorofile 6, Boondooa 5, Gemeos et Trend Design 4. Cibles : fin janvier 10 réponses ; fin mars 15 réponses (30 %) sur 8 questions ; fin juin 20 réponses (40 %), nommé dans 10.
- **Audit OpenSEO mensuel** : 0 problème critique, 0 avertissement ; score de performance mobile ≥ 90 sur les pages à enjeu.

### Lecture

| Ce que montrent les suivis | Ce que le chef fait faire |
|---|---|
| Positions en hausse, clics qui ne suivent pas | Titres et descriptions (taux de clic) |
| Positions qui stagnent sur une requête cible | Contenu de la page propriétaire face aux 3 premiers résultats réels, liens internes |
| Page qui chute de plus de 5 places | Diagnostic dans la semaine (concurrent, changement récent, mise à jour Google) |
| Carte qui stagne deux semaines | Une action hors site précise dans « À toi » |

## Projections chiffrées (2026-12-12)

Calculées à partir de la Search Console : 28 jours au 2026-12-09 = **47 clics, 7 209 impressions, taux de clic 0,65 %** ; six mois plus tôt (12 juin → 9 juillet) = 36 clics, 4 388 impressions, 0,82 %. Les impressions ont pris **+64 % en six mois** (environ +8,6 % par mois), les clics +31 %. Formule : clics = impressions × taux de clic ; leads = clics × conversion ; clients = leads ÷ 4 (`KPIS.md`). Ce sont des scénarios pour se situer, pas des promesses.

| Scénario | Hypothèse | Fin janv. 2027 | Fin mars 2027 | Fin juin 2027 | Fin oct. 2027 |
|---|---|---|---|---|---|
| **Prudent** | impressions +6 %/mois ; taux de clic 0,8 → 1,4 % ; conversion 2 % | 8 100 impr. · 65 clics | 9 100 · 91 | 10 800 · 130 | 13 700 · 192 (≈ 4 leads, 1 client/mois) |
| **Central** | impressions +9 %/mois (rythme actuel) ; taux de clic 1,0 → 2,0 % ; conversion 2 → 2,5 % | 8 550 · 86 | 10 100 · 131 | 13 100 · 223 | 18 500 · 370 (≈ 9 leads, 2 clients/mois) |
| **Ambitieux** | impressions +12 %/mois (pages nationales qui percent) ; taux de clic 1,2 → 2,8 % (top 3 sur les requêtes cibles) ; conversion 3 % | 9 000 · 108 | 11 300 · 181 | 15 900 · 350 | 25 000 · 700 (≈ 21 leads, 5 clients/mois) |

Repères : le scénario prudent tient à peu près les minimums de ce fichier, le central les cibles, l'ambitieux correspond à la « 1re place partout » de Maxens. Le taux de clic est le levier le plus rapide : à impressions égales, passer de 0,65 % à 1,3 % double les clics.

L'audit mensuel situe le mois en cours face à ces trois courbes (au-dessus, entre, en dessous) avec les chiffres ; le rapport Telegram donne seulement les clics face au minimum du mois. Maxens veut **des chiffres à chaque fois** : chaque constat du rapport porte son nombre, son évolution et l'objectif qui va avec.

## KPI de chaque trimestre (le bilan)

| Fin de trimestre | Ce qui doit être vrai au minimum |
|---|---|
| **Fin janv. 2027** | 65 clics Google par mois ; 3 requêtes commerciales en top 10 ; 6 articles santé publiés depuis novembre, l'étude médecine esthétique lancée ; hypothèses de conversion recalées |
| **Fin avr. 2027** | 110 clics par mois ; **un premier client venu de Google** ; 1 requête commerciale en top 3 ; taux de conversion ≥ 1,5 % |
| **Fin juil. 2027** | 165 clics par mois ; **1 client par mois venu de Google** (minimum atteint) ; 5 requêtes commerciales en top 3 |
| **Fin oct. 2027** | 200 à 400 clics par mois ; **1 client par mois au minimum, 2 en normal, 3 en parfait** ; plan de l'année 2 |

À chaque fin de trimestre, le chef écrit un bilan dans le journal : objectifs atteints ou non, cause principale des écarts, hypothèses recalées, et priorités du trimestre suivant.

## Comment le chef manage l'écart

Chaque lundi, il identifie **le maillon le plus faible de la chaîne** et y affecte la plus grande part du travail de la semaine :

| Ce qu'il observe | Diagnostic | Ce qu'il fait faire |
|---|---|---|
| Impressions en hausse, clics qui ne suivent pas | Le taux de clic coince | Titres et descriptions des pages en position 4 à 10 |
| Impressions qui stagnent | Pas assez de pages bien classées | Contenu des pages en position 11 à 20, liens internes, articles du groupe concerné |
| Visites Google sur une page, mais 0 intention | La page ne convertit pas (Clarity dit pourquoi : lecture, blocage ou départ immédiat) | **Conversion** : réponse plus nette, preuves (Merz, avis existants), appel à réserver un appel mieux placé, avec les blocs existants de la home |
| Intentions mais pas de leads confirmés | Le passage à l'acte coince | Vérifier les parcours formulaire et rendez-vous avec le `technicien`, et le signaler à Maxens |
| Leads présents mais peu de clients | L'offre ou la vente coince (hors SEO) | Le signaler à Maxens dans le rapport, sans rien changer au site |
| Sous le minimum du mois deux mois de suite | Le site seul ne suffit plus | « À toi » vise le levier hors site qui bloque (avis Google, fiche Google, annuaires, liens, preuves clients), avec un chiffre précis |

Il ne change pas la stratégie, il change **la répartition de l'effort** : par exemple 2 pages sur la conversion et 1 sur le taux de clic cette semaine, plutôt que 3 articles de plus.

## Tableau de bord (`seo-pilot/scorecard.md`)

Chaque lundi, le chef ajoute une ligne : date, impressions, requêtes en top 10, clics Google 28 j, dont hors marque, visites GA4, intentions, leads GA4, leads réels estimés, clients connus du mois, statut par rapport au minimum et à la cible du mois (`en avance`, `dans la cible`, `sous la cible`, `sous le minimum`), et l'écart prioritaire de la semaine.
