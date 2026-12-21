# Tests de titres (A/B avant / après)

Mis en place le 2026-12-19 à la demande de Maxens : faire cliquer davantage sur les pages déjà vues dans Google, en ne gardant un nouveau titre que s'il fait mieux, chiffres à l'appui.

## Pourquoi cette méthode

Un vrai test A/B SEO (deux groupes de pages similaires, l'un modifié, l'autre non, mesurés en même temps) demande des centaines de pages et des milliers d'impressions par jour. Le site n'en a pas : au 2026-12-16, 6 articles seulement dépassent 100 impressions en 3 mois. Tester les titres en publicité Google ne marche pas non plus (les annonces ne désignent pas fiablement le meilleur titre en résultats naturels, étude citée par Search Engine Land). On teste donc **une page à la fois, avant / après**, face à un **témoin apparié sur la position**, avec des règles fixées avant le lancement.

## Règles

1. **Éligibilité** : page en première page (position moyenne ≤ 12 sur 28 jours), au moins 100 impressions sur 28 jours, requête visée dont elle est la propriétaire (`RULES.md`), pas modifiée depuis 21 jours, et pas dans les 3 semaines qui suivent un changement en masse du site (le passage à 2027 du 2026-12-19 : aucun lancement avant le 2027-01-04).
2. **Une seule variable** : le title (et ses copies `og:` et `twitter:`). Description, H1 et contenu ne bougent pas pendant le test. Si la description doit changer, c'est un autre test, après.
3. **Écrit avant le lancement** : titre A (mot pour mot), titre B, hypothèse chiffrée, date de lancement, fin prévue (lancement + 31 jours). On ne change pas la règle de décision en cours de route.
4. **Au plus 3 tests en cours**, sur des pages différentes. Une page en test ne se retouche pas, sauf pour revenir au titre A.
5. **Mesure** : chaque lundi, `scripts/seo-pilot-data.mjs` écrit la section « Tests de titres » de `seo-pilot/data/latest.md` : avant (28 jours précédant le lancement) contre après (à partir de J+3), taux de clic, position, témoin (les autres pages du site, les jours où elles étaient à ±2 places de la position de départ), et P(B > A), la probabilité que le titre B ait un meilleur taux de clic que le titre A.
6. **Décision** (appliquée par la colonne « Lecture » du relevé, confirmée par le chef) :
   - avant J+21 : on ne conclut pas ;
   - la page perd plus de 2 places : retour au titre A ;
   - la position a bougé de plus d'une place : le taux de clic ne se compare pas, on prolonge ;
   - moins de 100 impressions après : on prolonge ;
   - P(B > A) ≥ 90 % et le taux de clic monte plus que celui du témoin : **titre B gardé** ;
   - P(B > A) ≤ 30 % : retour au titre A ;
   - sinon on prolonge, au plus jusqu'à 8 semaines ; sans gain net à 8 semaines, retour au titre A.
7. **Trace** : chaque lancement et chaque décision ont aussi leur entrée dans `seo-pilot/journal.md` (type `seo`, mention « test T… »). Un test fini passe au statut `gagné`, `perdu` ou `arrêté` dans le registre, avec sa décision et ses chiffres.
8. **Rapport Telegram** : la ligne « Fait » dit en mots simples ce qui a été lancé ou tranché (« test du titre référencement Annecy : gagné, 3 clics contre 0 »).

## Registre

Statuts lus par le script : `prévu` et `en cours`. Les autres (`gagné`, `perdu`, `arrêté`) restent pour l'historique.

| ID | Page | Requête | Statut | Lancement | Fin prévue | Titre A | Titre B | Hypothèse | Décision |
|---|---|---|---|---|---|---|---|---|---|
| T1 | /blog/articles/referencement-naturel-annecy/ | référencement naturel annecy | prévu | 2027-01-04 | 2027-02-04 | Référencement naturel Annecy : délais et méthode \| MSD Media | Référencement naturel à Annecy : délais, prix et méthode | Voir plus bas | |

### T1 : /blog/articles/referencement-naturel-annecy/

- Constat (Search Console, 2026-09-16 → 2026-12-16) : 154 impressions sur « référencement naturel annecy », position 7,4, **0 clic** ; page entière 160 impressions, 0 clic. Sur 2026-12-03 → 2026-12-17 : 46 impressions, position 6,6, 0 clic. Page propriétaire de la requête : celle-ci (seule page du site dessus ; /audit-seo-annecy/ n'a que « audit référencement naturel annecy »).
- Page de résultats (OpenSEO, 2026-12-19, ordinateur, France) : réponse IA, carte locale de 3 agences, puis des agences en positions 1 à 4. Notre page est 6e, et **Google n'affiche pas notre title** : il le réécrit en « Référencement naturel à Annecy : stratégie SEO Google … », avec la date « 9 avr. 2026 ».
- Titre B : la requête exacte en tête, avec « à » comme dans le titre que Google choisit ; « prix » ajouté parce que l'article a une section « Combien ça coûte ? » et que « Quel est le coût d'un référencement naturel ? » est une question posée sous la requête ; « | MSD Media » retiré (56 caractères, zone où Google réécrit le moins).
- Hypothèse : Google reprend notre title et le taux de clic passe de 0 % à au moins 2 % à position égale (environ 1 clic pour 50 impressions).
- Page gelée jusqu'au 2027-01-02 (modifiée le 2026-12-12) ; lancement le lundi 2027-01-04 par le chef de projet, après vérification de l'éligibilité.
- **Décision de Maxens du 2026-12-21** (réponse au « À toi » du rapport du 2026-12-21 : abaisser le seuil de 100 à 70 impressions ?) : **seuil inchangé pour l'instant, décision reportée**. La nouvelle page d'accueil est en cours de refonte (V2, mise en ligne prévue en janvier 2027) ; Maxens tranchera une fois qu'on aura vu ce que donne le site avec elle. D'ici là, T1 ne part pas et ne se relance pas dans « À toi ».
