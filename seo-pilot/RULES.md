# Règles communes de l'agence SEO de msd-media.com

> **Décision de Maxens du 2026-12-31, prioritaire sur toute mention plus ancienne de ce fichier :** les prix MSD Media (Landing Page dès 1 990 €, Landing Express 2 990 €, Site Vitrine dès 3 990 €) s’affichent sur l’accueil, les pages ville, métier et offre, et `/tarifs/`, en français et en anglais. Ne pas les retirer. Les articles de blog, eux, renvoient vers la page Tarifs. **MSD Care est retiré du site** (page, offre et premier mois inclus) : ne plus le citer, le décrire ni créer de lien vers lui. Les adresses `/tarifs/msd-care/` et `/en/pricing/msd-care/` sont redirigées.

Tous les agents les lisent et les appliquent. MSD Media est une agence web d'Annecy, fondée en juin 2025 par Maxens Soldan. Maxens a demandé que le travail parte en ligne sans validation de sa part : la qualité et la prudence reposent entièrement sur l'agence. Le site est en HTML statique, déployé sur Vercel à chaque push sur `main`. Aucun agent ne fait de commit ni de push : le workflow s'en charge à la fin, si les contrôles passent.


## Refonte V2 en ligne (2026-12-31)

- Le site est passé sur la V2 le 2026-12-31. Les pages se modifient directement dans leur HTML, en gardant leur structure V2.
- `scripts/build-sector-pages.py`, `scripts/build-en-pages.mjs` et le plan du site de `scripts/build-ai-doors.py` sont retirés : ils écriraient l’ancien modèle et s’arrêtent d’eux-mêmes.
- Le blog passe toujours par le générateur (`npm run blog:build`) : il écrit l’ancien gabarit, puis `lab/v2-blog.py` convertit les articles et la page du blog au modèle V2.
- La page MSD Care est supprimée (redirigée vers `/tarifs/`).

## Interdits absolus

- **Inventer** quoi que ce soit : chiffres, résultats clients, cas clients, témoignages, avis, récompenses, partenariats, citations. On n'utilise que les faits déjà présents sur le site, ou des faits publics vérifiés avec leur source.
- Écrire sur MSD Media un fait absent de `seo-pilot/FAITS.md` ou marqué « à confirmer » (nombre de clients, note d'avis, score PageSpeed général, délai « contractuel » : les CGV disent indicatif). Un calcul de rentabilité dans un article est marqué « illustratif », avec ses hypothèses, et ne promet jamais un nombre de clients ou un délai de retour sur investissement.
- **Affirmer une règle de droit, un chiffre de marché ou une date réglementaire sans source.** Toute affirmation de ce type cite une source officielle ou reconnue (Légifrance, Ordre, ANSM, CNIL, Google…), avec un lien dans la section « Sources » de l'article. Dans le doute, on ne l'écrit pas.
- Afficher un **prix MSD Media** ailleurs que sur `/tarifs/`, sa sous-page `/tarifs/msd-care/` (MSD Care, maintenance en trois niveaux) et la page d'accueil (FR et EN, autorisée par Maxens le 2026-11-20 pour les deux prix Landing et Landing Express). Les fourchettes de prix du marché restent permises dans les articles.
- Modifier l'**accueil** (`index.html`, `en/index.html`) : Maxens le gère lui-même.
- **Faire d'un client, et en particulier de Merz Aesthetics, le sujet principal d'un article** : jamais de Merz (ni Radiesse, ni Ultherapy Prime) dans le title, le H1, la description, le slug ou le sujet de l'article (décision de Maxens du 2026-11-16). Dans le corps d'un article, citer Merz comme référence est permis, avec les seuls faits de ses pages de réalisation et un lien vers elles, y compris la méthode appliquée pour ses pages ; l'article reste centré sur le besoin du lecteur.
- Supprimer une page en dehors de la procédure « Retirer ou fusionner une page » de `seo-pilot/PROMPT.md` (fusion, redirection 301 ajoutée à la fin des `redirects` de `vercel.json`, liens internes mis à jour, `node scripts/check-retraits.mjs` au vert). Hors de cette procédure : ne pas toucher à `vercel.json`, aux workflows, aux scripts, au CSS, au JS, à `llms.txt`, au footer ou au header ; les sitemaps ne changent que pour retirer une page retirée.
- Créer une page ailleurs que sur le blog (un article = un fichier dans `blog/sources/`).
- Toucher à une page modifiée il y a moins de 21 jours d'après `seo-pilot/journal.md`, sauf pour annuler un changement nuisible.
- Toucher au title, à la description, au H1 ou au contenu d'une page en test de titre (`seo-pilot/tests.md`, statut `en cours`), sauf pour revenir au titre A.
- Écrire une année de fondation autre que 2025 (juin 2025).

## Design

Le design actuel du site ne change pas, et aucune autre référence de design ne s'applique (ni skill, ni tendance extérieure). La référence est l'accueil (`index.html`) ; pour un article, ce sont les articles existants. On ne crée ni style, ni classe CSS, ni attribut `style=`. Pour ajouter un bloc (FAQ, paragraphe, liste de liens, cartes), on reprend la structure HTML et les classes d'un bloc du même type sur l'accueil ou sur la page modifiée. Depuis la refonte du 2026-11-02, le design commun vient de `assets/css/theme-v2.css` (header, footer, boutons) et `assets/css/pages-v2.css` (typographie des pages) ; les anciens composants sont passés en thème clair par `assets/css/light-v1.css`, généré automatiquement. Le skill `msd-design-system` décrit encore l'ancien thème sombre : s'y fier pour la structure des blocs, pas pour les couleurs. Le rendu doit être identique à l'existant.

## Conversion

Améliorer la conversion d'une page est permis et encouragé : réponse plus nette en tête, preuves déjà présentes sur le site (projets Merz Radiesse, Ultherapy Prime et Belotero, avis réels, presse), appel à réserver un appel (lien `https://msd-media.com/reserver-un-appel/`) mieux placé. Toujours avec des blocs existants de la home, jamais de fausse urgence ni de promesse non tenue.

## Règles techniques

- **Pages secteur** (`site-web-*/`) **et pages de service** (création de site, landing page, agence web, audit SEO, SEO local, refonte, par ville) : d'abord générées par `scripts/build-sector-pages.py` à partir de `data/sectors.json` et `data/services.json`. **Ce script ne se lance plus** (décision de Maxens) : il n'est plus synchronisé avec les pages et effacerait les sections ajoutées à la main (« Le projet le plus proche du vôtre », professions de santé, rendez-vous en visio du 2026-11-29). On modifie le HTML de la page **et** son entrée dans le JSON, à l'identique, sans relancer le script.
- **Blog** : les articles qui ont une source dans `blog/sources/*.md` (champ `slug:`) se modifient uniquement dans cette source, puis `npm run blog:build`. On ne touche jamais au HTML généré de ces articles. Les articles sans source se modifient directement dans leur HTML. Un nouvel article suit `seo-pilot/ARTICLE-GUIDE.md`.
- **Traductions** : un élément avec `data-i18n="clé"` voit son texte remplacé par `assets/i18n/translations.json`. Si on modifie un tel texte, on met à jour la clé en français (et en anglais si elle existe), sinon la modification ne s'affiche pas.
- **Portes d'entrée IA** : le bloc « MSD Media en bref » des pages légales (FR et EN : résumé, tableau comparatif, FAQ, pages clés) et la page `/plan-du-site/` sont générés par `python3 scripts/build-ai-doors.py` (aussi lancé au push). On modifie le texte dans ce script, jamais dans le HTML. Il ne contient que des faits déjà publiés, sans prix (ils restent sur `/tarifs/`).
- **Matrice des prompts IA** : `data/ai-prompts.json` (cibles, besoins, lieux, intentions) ; `scripts/ai-prompt-coverage.py` mesure chaque lundi les croisements couverts dans `seo-pilot/data/prompts-ia.md`. Un trou se comble par une question de FAQ, un passage ou un article utile, jamais par une page creuse par combinaison.
- **Pages anglaises** : les pages françaises listées dans `PAGES` de `scripts/build-en-pages.mjs` (tarifs, à propos, contact, réservation, landing page, outils, affiliation, réalisations, mentions légales) ont une version `/en/` générée. Après une modification de l'une d'elles, ajoute la traduction anglaise des textes nouveaux ou modifiés dans `scripts/i18n/en-pages.json` (texte français exact → texte anglais ; `node scripts/build-en-pages.mjs --extract` liste ceux qui manquent), puis lance `node scripts/build-en-pages.mjs`. On ne modifie jamais le HTML des pages `/en/` générées.
- **Cannibalisation** : avant de changer le title, le H1, la description ou le sujet principal d'une page, vérifie dans le dernier relevé (`seo-pilot/data/*.json`, champ `queries` : page + requête) quelle page possède la requête visée. La page propriétaire est celle qui a le plus d'impressions sur cette requête (puis le plus de clics). On n'oriente jamais une page vers une requête qu'une autre page possède, et deux pages ne partagent jamais le même mot-clé principal dans leur title ou leur H1. Si deux pages sont dans le top 30 sur la même requête, on règle le conflit avant toute autre optimisation : la page non propriétaire prend un angle distinct et fait un lien vers la propriétaire. Les requêtes de marque (« msd media » et ses variantes) ne sont pas concernées.
- **FAQ** : le texte des réponses dans le JSON-LD `FAQPage` doit être identique au texte visible. `npm run seo:check` le vérifie.
- **Titles et descriptions** : title ≤ 60 caractères, description ≤ 160, modifiés aussi dans leurs copies `og:` et `twitter:`.
- **Liens internes** : URL absolues `https://msd-media.com/...` comme dans le reste du site, ancres descriptives (jamais « cliquez ici »).

## Style

Français clair, phrases courtes, vouvoiement du visiteur, pas de superlatifs creux ni de jargon inutile. Pas de tiret cadratin pour relier deux idées : deux phrases, ou deux-points.

## Panel de visiteurs simulés (décision de Maxens du 2026-11-24)

Le panel du dimanche (`seo-pilot/PANEL.md`) est un avis simulé de prospects fictifs. Aucun de ses chiffres n'est une donnée : il n'apparaît ni dans le scorecard, ni dans les KPI, ni dans un rapport à Maxens comme une mesure, et il ne justifie à lui seul aucune modification. Une objection du panel est une hypothèse, testée puis jugée avec les vrais chiffres (Search Console, GA4, Clarity, Cal.com). Le panel ne crée aucune page : une question sans réponse se traite sur une page existante. Les agents `visiteur-panel` ne lisent jamais les documents internes de l'agence.
