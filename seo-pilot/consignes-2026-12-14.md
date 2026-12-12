# Consignes de Maxens pour le passage du lundi 2026-12-14

Écrites le 2026-12-12 en session locale, à la demande de Maxens. **À lire en premier : ce fichier passe avant le plan du 2026-12-14 noté dans le journal.**

## Message de Maxens au chef d'équipe (2026-12-12, soir)

« Je t'ai mis à disposition un outil, OpenSEO Pro : utilise-le au maximum. Je veux voir une évolution, la courbe de référencement qui monte : plus d'impressions, plus de clics, du trafic, des gens, des clients. On va tout défoncer sur cet aspect-là. » Et : « Je ne veux pas être premier qu'à Annecy, je veux être premier partout. On peut commencer par Annecy, mais le but c'est partout. » (Annecy d'abord, puis la France sur les landing pages et la santé esthétique : `STRATEGY.md`.)

Ce que ça change dès ce passage :
- OpenSEO d'abord à chaque décision (règles et plafonds relevés dans `OUTILS.md`) ;
- les nouveaux objectifs sont dans `KPIS.md`, section « Indicateurs OpenSEO », avec leur point de départ du 2026-12-12 ;
- le rapport Telegram montre ces indicateurs et leur évolution (voir plus bas), pour que Maxens voie la progression chaque semaine.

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

6. **Reste de l'audit OpenSEO du 2026-12-12** (le plus simple est fait, voir le journal du 2026-12-12) :
   - titles de plus de 60 caractères sur des articles : /blog/articles/apparaitre-chatgpt-perplexity-google-ia/ (70), /blog/articles/site-internet-medecine-esthetique-ce-qui-est-autorise/ (73), /template-landing-page/ (71), /blog/articles/coaching-maxime-sciare-dirigeant-agence/ (66). À raccourcir seulement si la page n'a pas de clics hors marque et n'est pas gelée, en passant par la source du générateur. L'article avis Google médecin (title 70, description 164) est traité au point 1 ;
   - décalage de mise en page (CLS 0,19 sur ordinateur) sur /blog/articles/maxens-soldan/ : le texte se recale quand la police se charge, à confier au technicien (proposition seulement : un changement visuel demande l'accord de Maxens) ;
   - relancer l'audit OpenSEO une fois par mois (premier lundi), pas plus.

## Rapport Telegram

Le verdict commence par ce sujet : d'où vient la perte de clics, chiffres à l'appui, ce qui a été fait, ce qui est attendu, et à quelle date. Pas de demande d'avis Google dans « À toi » : Maxens s'en occupe.

Ajouter un bloc **« Indicateurs OpenSEO »** (à garder chaque semaine) : carte « agence web annecy » X/25 ; requêtes Annecy en top 10 ; requêtes France en top 10 et top 20 ; la plus forte hausse et la plus forte baisse de la semaine ; domaines référents ; visibilité IA (point de départ cette semaine). Chaque chiffre avec son évolution et l'objectif de fin janvier de `KPIS.md`.

## OpenSEO : ce qui est déjà fait et acheté (2026-12-12, par Claude avec Maxens)

Maxens a pris l'offre Pro. Ne rachète pas ce qui suit : lis-le (gratuit) dans le projet OpenSEO msd-media.com (contexte, journal de recherche, suivis).

**Réglages faits** : marché du projet passé en France / français ; marque « MSD Media » ; 10 concurrents et 10 pages clés dans le contexte ; section « fiche-google » (cid 542952958855036201).

**Suivis automatiques en place** (lecture gratuite, à lire au début de chaque passage) :
- Positions France, 19 requêtes (tracker `d4388bc2-3809-41bd-8927-ef09ff571523`) et Annecy, 15 requêtes (tracker `461fd91d-1958-415e-a2d5-1c8f4719b107`) : mobile, profondeur 50, chaque dimanche 23 h (Paris). Lire avec `get_rank_tracker`, l'évolution avec `get_rank_history`.
- Carte Google (Local SEO, tracker créé dans l'interface) : MSD Media, 5 requêtes (agence web, création site internet, agence SEO, création site web, référencement naturel Annecy), grille de 25 points sur 8 km, chaque samedi. Lire avec `get_local_rank_tracker`.
- Visibilité IA : 10 questions (Annecy, landing page, santé, IA) sur ChatGPT, Gemini, Perplexity, AI Overviews et AI Mode, chaque dimanche 21 h (Paris). Lire avec `get_ai_visibility_results`.
- Audit du site (145 pages + Lighthouse sur 20) lancé le 2026-12-12 : lire avec `get_audit_issues`.
Coût de ces suivis : environ 4 $ par mois au total. Le reste du budget sert aux analyses ponctuelles.

**Constats du 2026-12-12** (SERP réelles, Google France et Annecy) :
1. **Article avis Google médecin** (`/blog/articles/avis-google-medecin-que-repondre/`) : absent du top 30 sur « avis google médecin » (50/mois) et « supprimer avis google médecin » (70/mois, KD 0). En tête : caducee.net, veille-acteurs-sante, kipful.com, conseil-national.medecin.fr, lonasante.com (« Guide 2026 », n°1 sur supprimer), sanistas.com, medapulse.fr, reputaweb.fr, e-reputation.agency. Réponse IA de Google sur les deux. Les gagnants sont des guides pratiques « supprimer / signaler / répondre » datés 2026 et des sources santé.
2. **« agence seo annecy » = 720 recherches/mois, KD 0, et « consultant seo annecy » = 210, KD 0** : les plus gros volumes locaux, et MSD absent du top 30. Search Console montre une cannibalisation : /audit-seo-annecy/ (97 impressions, position 40) et /seo-local-annecy/ (position 17). /seo-local-annecy/ n'a jamais été touchée et son titre (« SEO Local Annecy : Google Maps et Leads Qualifiés ») ne contient pas « agence SEO ».
3. **Annecy organique** : référencement naturel annecy 5e, audit seo annecy 3e, refonte site internet annecy 8e, landing page annecy 2e ; absent du top 30 sur agence web annecy (320/mois), création site internet annecy (110), création site web annecy (90), agence digitale annecy. Sortlist et La Fabrique du Net (comparatifs d'agences) sont en tête sur agence web annecy.
4. **Carte Google** (agence web annecy, grille 5x5 de 1,5 km) : MSD 1er seulement au point de son adresse, absent de 21 points sur 25. Siclem domine. Les fiches devant ont 20 à 77 avis contre 5.
5. **Liens** : MSD 100 domaines référents ; Siclem 131, Julie Web Concept 116, Monsieur Mot-Clé 227, Boondooa 908 (surtout « réalisé par » en pied de page des sites clients). Annuaires communs aux concurrents et absents chez nous : top-agence-web.fr, resultat-seo.fr, agences-web-france.com, webmaster-autour-de-moi.fr, gowork.fr, top-developpeur-web.fr.
6. **Volumes nationaux** : agence web strasbourg 480/mois (KD 20) ; agence web santé 70 ; création landing page 70 ; agence landing page 50 (MSD 11e) ; prix landing page 30 (MSD 19e).

**Actions du passage, dans cet ordre** (en plus des actions 1 à 5 ci-dessus, qu'elles précisent) :
- **A. Article avis Google médecin** : comparer avec lonasante, sanistas, medapulse (structure, date, étapes de suppression, modèles de réponse) et décider. Arrêter le test de conversion si la correction l'exige (autorisé). Titre et contenu orientés « supprimer / signaler / répondre », année 2026 visible.
- **B. /seo-local-annecy/ devient la page « agence SEO Annecy »** : title, meta description, H1 et premier paragraphe visent « agence SEO Annecy » (et « consultant SEO »), en gardant le SEO local. Lien depuis /audit-seo-annecy/ avec l'ancre « agence SEO à Annecy » seulement si /audit-seo-annecy/ n'est plus gelée (changée le 2026-12-06 : gelée jusqu'au 2026-12-27, donc pas cette semaine). Base de départ à noter au journal.
- **C. Titres des pages en première page sans clic** (action 3), en regardant les titres affichés à côté (SERP déjà achetées : relire le journal de recherche avant d'en racheter).
- **D. « À toi »** : Maxens a déjà dans son agenda pour le 2026-12-13 les annuaires de la liste 5, les comparatifs Sortlist et La Fabrique du Net, et une actualité par semaine sur la fiche Google. Les liens « réalisé par » sur les sites clients sont déjà faits là où c'est possible (pas sur les sites Merz). Les horaires 24 h/24 de la fiche sont voulus. Ne lui redemande rien de tout ça ni d'avis : l'« À toi » de cette semaine se limite à ce que ton diagnostic aura trouvé de nouveau, ou reste vide.
Rapport Telegram : une ligne « Local » avec la grille de la carte (points visibles sur 25) et une ligne `OpenSEO : <dépensé> sur <B>, reste <solde>`.
