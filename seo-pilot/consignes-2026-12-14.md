# Consignes de Maxens pour le passage du lundi 2026-12-14

Écrites le 2026-12-12 en session locale, à la demande de Maxens. **À lire en premier : ce fichier passe avant le plan du 2026-12-14 noté dans le journal.**

## La priorité unique du passage

Maxens : les clics Google et les clics hors marque sont sous le minimum de décembre (`KPIS.md`), « ce n'est pas normal », c'est **la priorité à redresser**, et ce qui clique encore est **à stabiliser et à garder au maximum**. Il veut lundi une analyse complète et des actions, pas un report.

Le reste du plan du 2026-12-14 (retraits, propriétaire de « agence landing page », passage à 2027 de l'article prix, article ChatGPT, questions longues) passe **après**. Ce qui ne tient pas dans le passage glisse au 2026-12-21 : le dire en une ligne.

## Ce qui est déjà établi (Search Console, session du 2026-12-12)

Clics par page, 28 jours, 2026-11-12 → 2026-12-09 comparé à 2026-10-15 → 2026-11-11 : **48 contre environ 80**.

- **La marque monte** : « msd media » 14 → 25 clics ; accueil 15 → 23. Ne pas toucher à ce qui la porte (title, H1 et données structurées de l'accueil, déjà gelés jusqu'en janvier).
- **Toute la perte est hors marque**, et près de la moitié vient d'une seule page :

| Page | Clics avant → après | Position avant → après |
|---|---|---|
| /blog/articles/avis-google-medecin-que-repondre/ | 26 → 7 | 7,4 → 12,5 |
| /en/ | 9 → 6 | 7,6 → 13,3 |
| /blog/articles/publicite-chirurgie-esthetique-decret-2026/ | 4 → 2 | 5,9 → 6,7 |
| /a-propos/ | 3 → 1 | 3,4 → 4,9 |
| /blog/articles/site-internet-dentiste-ce-qui-est-autorise/ | 3 → 1 | 11,7 → 26,1 |
| /agence-web-annecy/ | 2 → 0 | 22,4 → 38,6 |
| /blog/articles/combien-coute-landing-page-france-2026/ | 1 → 0 | 9,1 → 15,1 |

- **Article avis Google médecin, position par jour** : entre 5 et 8 jusqu'au 2026-11-25, puis 14 le 26, 19,5 le 28, 27,7 le 29, et entre 10 et 21 depuis (14 le 2026-12-10). **La chute commence avant** le test de conversion (2026-11-30) et la réécriture des articles (2026-12-01 et 02). Le 2026-11-24 et le 2026-11-26, seuls le footer et l'accueil ont changé (git). Cause probable : la mise à jour de Google ou un concurrent, **à vérifier, pas acquise**.
- Données moins sûres : la session n'avait pas GA4 ni Clarity ; OpenSEO a 1 crédit (aucune page de résultats Google réelle lue).

## Ce qu'il faut faire lundi, dans l'ordre

1. **Diagnostic de l'article avis Google médecin** (`analyste-data` puis `analyste-concurrence`) :
   - requêtes perdues : comparaison requête × page sur les deux périodes, puis jour par jour autour du 2026-11-26 ;
   - qui a pris la place sur « avis google medecin », « supprimer avis google medecin » et « répondre avis google medecin » (recherche web : quelles pages, quelle date, quel angle) ;
   - effet éventuel des changements du 2026-11-30 au 2026-12-04 sur le texte (comparer la version d'avant à celle d'aujourd'hui avec git : sections retirées ou déplacées, réponse courte, FAQ).

   Décision : si la cause est le texte, le corriger. Si c'est la concurrence, renforcer la page sur ce qui manque. Le test de conversion (bilan prévu le 2026-12-21) **peut être arrêté avant terme** si le diagnostic le justifie : c'est la page qui apportait le plus de clics hors marque. Une seule variable à la fois, notée dans le journal.

2. **Même diagnostic, plus court, pour les autres pages du tableau** : pour chacune, une cause et une décision (agir, attendre, ou rien). /en/ compte : vérifier ses requêtes (marque anglaise ou non).

3. **Taux de clic des pages en première page sans clic** : ce sont celles en position 1 à 10 avec au moins 20 impressions et 0 clic. Titles et descriptions sur le modèle de /audit-seo-strasbourg/ (2026-12-11) : les mots exacts des requêtes, le problème de l'internaute, une promesse vraie. **Exclure** /audit-seo-strasbourg/ et /blog/articles/referencement-naturel-annecy/, changées les 11 et 12 décembre ; et toute page encore dans son gel de 21 jours.

4. **Stabiliser** : aucun changement sur une page qui fait encore des clics hors marque (décret publicité esthétique, /recrutement/, /a-propos/), sauf si le diagnostic montre une perte en cours.

5. **Suivi** : une ligne « Clics hors marque » dans le rapport Telegram, avec le chiffre de la semaine et la page qui pèse le plus.

## Rapport Telegram

Le verdict commence par ce sujet : d'où vient la perte de clics, chiffres à l'appui, ce qui a été fait, ce qui est attendu, et à quelle date. Pas de demande d'avis Google dans « À toi » : Maxens s'en occupe.

## OpenSEO (ajout du 2026-12-12)

Maxens a pris l'offre Pro d'OpenSEO pour ce passage (règles et plafonds dans `OUTILS.md`, section 2). Lis le solde avec `whoami` au début. S'il est actif, sers-t'en dans cet ordre :
1. Pages de résultats Google réelles en France (location 2250, `fr`) pour les requêtes perdues par l'article avis Google médecin : qui a pris sa place, réponse IA, carte, pubs. C'est la base du diagnostic de l'action 1.
2. Pages de résultats des pages en première page sans clic (action 3) : titres et descriptions affichés à côté des nôtres, avant de réécrire.
3. Étude des concurrents et de leurs liens (`openseo-competitive-landscape`, `openseo-link-prospecting`) : 10 à 15 pistes de liens classées du plus facile au plus utile, qui vont dans « À toi ».
4. Création d'un suivi de 20 requêtes clés, lancé à la main (pas de programmation automatique).
Dans le rapport Telegram, une ligne : `OpenSEO : <dépensé> sur <B>, reste <solde>`.
