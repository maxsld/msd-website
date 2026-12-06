# Audit mensuel msd-media.com — décembre 2026

Fait le 2026-12-06 (passage avancé du lundi 2026-12-07). Sauf mention contraire : Search Console, 28 jours du 2026-11-06 au 2026-12-03, comparés au relevé du 2026-11-03 (2026-10-04 → 2026-10-31).

## Verdict
Le site est vu une fois et demie plus qu'il y a un mois, mais presque personne ne clique hors de la marque, et personne ne réserve : 7 865 impressions, 62 clics dont 34 hors marque par page d'entrée (42 il y a un mois), 0 lead.

La cause principale n'est plus le contenu. Dix recherches commerciales sont en première page avec 0 clic, la seule page qui apportait des clics réguliers (l'article avis Google médecin) perd 3 places (7,7 → 10,6) et un tiers de ses clics (22 → 14 en une semaine), et les pages santé reculent ensemble depuis la mise à jour Google de novembre. Ce qui manque est ce que le site ne peut pas produire seul : des avis, des fiches d'annuaires revendiquées, des liens. S'y ajoute un problème technique probable sur la page de réservation (voir priorité 1).

## Les trois priorités du mois
1. **Réparer la réservation.** La page en deux étapes mise en ligne le 2026-12-05 n'affiche probablement aucun créneau : la règle de sécurité du site (CSP de `vercel.json`) n'autorise ni `api.cal.com` ni `app.cal.com`, que la page appelle. Reproduit en local par le technicien, non vérifié en ligne. Seul Maxens peut corriger. Tant que ce n'est pas réglé, aucun chiffre de conversion de décembre n'est fiable.
2. **Les clics hors marque.** 10 clics sur la dernière semaine complète (23 → 13 → 15 → 10, Search Console). Dix requêtes commerciales en top 10 font 0 clic (« référencement naturel annecy » 74 impressions en 7,2 ; « maintenance site wordpress annecy » 28 en 4,1). Les titles réécrits le 2026-11-30 se jugent le 2026-12-21.
3. **L'autorité.** 0 citation sur 18 prompts au dernier relevé IA (2026-11-09), 5 avis Google contre une trentaine pour l'agence la plus citée à Annecy, et une fiche La Fabrique du Net qui semble non revendiquée alors que cet annuaire tient les résultats sur « agence web Annecy ».

## Chiffres clés
| Indicateur | Valeur | Il y a un mois | Source |
|---|---|---|---|
| Clics Google | 62 | 55 | Search Console, 28 j |
| dont hors marque (par page d'entrée) | 34 | 42 | Search Console, calcul de l'analyste |
| dont hors marque (requêtes visibles) | 2 | 2 | Search Console |
| Impressions | 7 865 (6 424 hors URL redirigées) | 5 436 (4 336) | Search Console |
| Taux de clic | 0,79 % | 1,01 % | Search Console |
| Requêtes où le site apparaît | 588 | 357 | Search Console |
| Requêtes en top 10 | 101 | 89 | Search Console |
| Requêtes en top 3 | 40 (dont 4 hors marque à 5 impressions ou plus) | 19 | Search Console |
| Visites Google mesurées | 23 | 25 | GA4, minimum (cookies acceptés) |
| Intentions (clic vers la réservation) | 2 | 4 | GA4 |
| Leads Google | 0 (estimation réelle : 0) | 0 | GA4 |
| Rendez-vous Cal.com | 0 en novembre | 0 en octobre | ventes-pilot/journal.md |
| Domaines référents | non mesuré | non mesuré | OpenSEO sans crédits |
| Avis Google | 5 (relevé de novembre, non revérifié) | 5 | fiche Google |
| Pages dans le sitemap | 139 | non relevé | contrôle du technicien |
| Pages vues dans Google | 116 | 118 | Search Console |
| Citations IA | 0 / 18 prompts (relevé du 2026-11-09, non refait) | 0 / 18 | IA-CITATIONS.md |

Face aux objectifs de décembre (KPIS.md) : clics entre le minimum et la cible (62 pour 55 à 70), en recul pour la 3e semaine (82 → 79 → 77 → 62) ; hors marque sous le minimum (2 pour 5) ; impressions, requêtes, top 10 et top 3 à la cible ou au-dessus ; leads au minimum (0).

## Ce qui marche
- **La marque tient et monte** : « msd media » 48 impressions, 19 clics, position 4,1 (6,2 il y a un mois). L'accueil passe de 19 à 23 clics.
- **L'article sur le décret de chirurgie esthétique** (publié le 2026-11-03) : 130 impressions, 3 clics, position 6,5. C'est le seul contenu récent en première page avec des clics.
- **La couverture** : 588 requêtes contre 357, 101 en top 10. Le site apparaît sur beaucoup plus de recherches, surtout loin (position moyenne 30).

## Ce qui ne marche pas, et ce qu'on arrête
- **Le groupe landing page n'a aucune requête en top 10.** « agence landing page » recule de 9,7 à 13,3 et reste portée par l'ancienne adresse redirigée ; « prix landing page » sort de la première page (8,9 → 13,7). Le nouveau comparatif (2026-12-01) n'a pas encore d'impressions sur ces requêtes. Bilans les 14 et 24 décembre, sans autre changement d'ici là.
- **Les pages locales d'Annecy s'effondrent sur leurs requêtes principales** : « refonte de site internet annecy » 3,7 → 44,0 ; « audit seo annecy » 3,5 → 18,0 ; « agence web annecy » 25,1 → 42,3. Les titles d'octobre ont été annulés le 2026-11-30 ; bilan le 21 décembre.
- **Les pages santé reculent ensemble** depuis la mise à jour de novembre : article dentiste 11,6 → 25,6, /site-web-medecin/ 5,0 → 40,7, article médecine esthétique 114 → 12 impressions. Aucune cause technique dans le dépôt (canonical, robots, sitemap et liens corrects). On ne retouche pas ces pages avant la fin de la mise à jour de décembre.
- **Les articles santé sont arrêtés par l'accès aux sources.** L'article du jour (site de psychologue) n'a pas été publié : aucune source officielle ne se lit depuis la session (Légifrance, service-public, economie.gouv). On n'écrit pas de droit de mémoire. Même blocage pour le passage à 2027 des articles datés.
- **Retraits** : aucun ce mois-ci. Six articles sans aucune impression sur trois relevés attendent la décision du 2026-12-13 (dont l'article « agence landing page MSD Media » et quatre guides SEO local et IA de 2026).
- **Sujets écartés du calendrier** : 6 sujets hors santé (devis de landing page, coach, Haute-Savoie, trois sujets Munich), selon la décision du 2026-11-10.

## Requêtes qui comptent
Volume OpenSEO non disponible ce mois-ci (crédits épuisés). Position d'il y a un mois entre parenthèses.

| Requête | Volume (OpenSEO) | Position | Impressions | Clics | Page | Lecture |
|---|---|---|---|---|---|---|
| agence landing page | n. d. | 13,3 (9,7) | 128 | 0 | ancienne adresse redirigée | recule, transfert non fait |
| prix landing page | n. d. | 13,7 (8,9) | 115 | 0 | article prix | sortie de la page 1 |
| agence création de landing page | n. d. | 20,5 (14,2) | 73 | 0 | ancienne adresse | recule |
| supprimer avis google medecin | n. d. | 22,0 (21,6) | 122 | 0 | article avis Google | stable, page 3 |
| avis google médecin | n. d. | 21,4 (14,1) | 38 | 0 | article avis Google | recule |
| référencement dentiste | n. d. | 20,3 et 22,0 (16,0 et 13,1) | 41 | 0 | article dentiste | recule avec la santé |
| creation site internet annecy | n. d. | 51,3 (52,0) | 182 | 0 | /creation-site-web-annecy/ | vue, page 5 |
| agence web annecy | n. d. | 42,3 (25,1) | 59 | 0 | /agence-web-annecy/ | chute |
| référencement naturel annecy | n. d. | 7,2 (9,2) | 74 | 0 | article | page 1, zéro clic |
| maintenance site wordpress annecy | n. d. | 4,1 (3,5) | 28 | 0 | article maintenance | top 5, zéro clic |
| refonte de site internet annecy | n. d. | 44,0 (3,7) | 29 | 0 | /refonte-site-web-annecy/ | effondrée |
| audit seo annecy | n. d. | 18,0 (3,5) | 17 | 0 | /audit-seo-annecy/ | page 2, corrigée le 30 nov. |

## Canaux et panel
GA4, 28 jours, tous canaux (minimums) : Google 23 visites (28 avant), 2 intentions, 0 lead ; direct 32 (37), 0 intention ; LinkedIn 1 (2) ; IA 0 (2) ; autres sites 1 visite, 1 lead (designrush.com). Le seul lead du mois vient donc d'un annuaire. Cal.com : 0 rendez-vous en octobre et en novembre, source non renseignée.

Plan commercial : objectif de décembre 3 appels de découverte toutes sources ; Google en a apporté 0 en novembre. La page qui bloque est d'abord la réservation elle-même (priorité 1).

Seules 37 % des visites cliquées dans Google sont vues par GA4 (23 pour 62 clics ; 52 % mi-novembre), depuis que la mesure attend le consentement. Les clics en anglais envoient un événement générique au lieu de l'événement de réservation.

Panel : statut `fiable` (premier contrôle du 2026-12-06, 2 accords sur 3), à lire avec prudence. Objection du mois qui a donné un test : « vous n'avez jamais fait de site pour quelqu'un comme moi », d'où la section « Le projet le plus proche du vôtre » sur 11 pages secteur (2026-11-29). Bilan le 2026-12-20 ; aucun chiffre réel pour l'instant.

## Autorité
Domaines référents : non mesurés ce mois-ci. Avis Google : 5. Trustpilot : chaque avis publié est noté 5 / 5. Citations IA : 0 sur 18 au relevé du 2026-11-09 ; les corrections faites depuis (comparatif landing page, FAQ Haute-Savoie, page À propos) ne peuvent pas être jugées avant un relevé fait après le 2026-12-28.

D'après les seuls résumés du moteur de recherche (aucune fiche n'a pu être ouverte) : La Fabrique du Net tient les résultats sur « agence web Annecy » et MSD Media n'y apparaît que dans la catégorie design UX/UI, avec une fiche affichée « non inscrite » ; DesignRush situerait l'agence à Blagnac ; 118712 l'afficherait « ouverte 24 h/24 ».

**L'opportunité du mois** : revendiquer la fiche MSD Media sur La Fabrique du Net (espace agence), y cocher « Agence web » et « Site internet », et y obtenir 3 avis clients vérifiés. C'est la source que les IA et Google reprennent sur les prompts 1 et 5 du relevé.

## Production de l'équipe
Depuis le 2026-11-09, face à l'échéance « 1 mois » de KPIS.md :

| | Livré | Objectif |
|---|---|---|
| Articles de l'agence | 2 (webdesigner Annecy, dispositif médical) ; l'article du jour est bloqué | 2 |
| Changements de pages | 14 (2 le 16 nov., 3 le 23, 6 le 30, 3 le 6 déc.) | 6 à 10 |
| Tests de conversion | 1 (article avis Google, 30 nov.) | 1 à 2 |
| Bilans à 21 jours | tous rendus (3 ce jour : 2 prolongés, 1 gardé) | tous |
| Audits technique et accessibilité | 1 + 1 (ce jour) | 1 + 1 |
| Score de citations IA | 1 (0 / 10, valeur de référence) | 1 |
| Premier lot d'accessibilité HTML | en ligne ce jour (formulaire de contact) | fait |

Hors de ce compte, Maxens a fait réécrire tous les articles, restructurer les 13 pages secteur et publier le comparatif landing page (1er au 3 décembre). Ces changements se superposent à tous les tests en cours : les bilans de décembre le diront.

Audit technique : contrôles du site au vert, 0 lien mort, 413 redirections cohérentes. À corriger par Maxens : la règle de sécurité de la réservation, le suivi des clics de réservation en anglais, le dossier `graphify-out/` publié et indexable, le hreflang de `/plan-du-site/`.

Accessibilité : 2 erreurs bloquantes. Celle du HTML (7 champs du formulaire de contact sans libellé) est corrigée ce jour. Reste l'absence d'indicateur de focus au clavier (CSS, à Maxens), et des contrastes un peu sous le seuil (4,4 pour 4,5).

## À toi
1. **Ouvrir msd-media.com/reserver-un-appel/ et vérifier que les créneaux s'affichent.** Sinon, ajouter `https://api.cal.com` à `connect-src` et `https://app.cal.com` à `script-src` dans `vercel.json`.
2. **Revendiquer la fiche La Fabrique du Net** et y demander 3 avis ; au passage, corriger la ville sur DesignRush, qui a apporté le seul lead du mois.

Limites : le réseau de la session est filtré, donc rien n'a été vérifié en ligne (site, redirections, fiches d'annuaires, sources juridiques, tableau de bord Google de la mise à jour de décembre). OpenSEO n'a plus de crédits : ni volumes, ni backlinks, ni visibilité IA, ni classement Google Maps. Le relevé des citations IA n'a pas été refait (dernier : 2026-11-09). Clarity ne contient cette semaine que des sessions locales. Les clients signés et les souscriptions MSD Care ne sont connus que de Maxens.
