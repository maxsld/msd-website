---
status: "published"
title: "Accessibilité web obligatoire en 2026 : ce que la loi impose"
seoTitle: "Accessibilité web obligatoire 2026 : ce que la loi impose"
date: "2026-08-18"
description: "Accessibilité web en 2026 : qui est concerné (secteur public, grandes entreprises, vente en ligne), ce que demande le RGAA et quoi corriger en premier."
image: "https://msd-media.com/assets/img/stock/photo-1516387938699-a93567ec168e.webp"
tags: ["accessibilité web", "RGAA", "European Accessibility Act", "conformité site web", "WCAG", "MSD Media"]
slug: "accessibilite-web-obligatoire-entreprises-2026"
keyword: "accessibilité web obligatoire entreprise"
updated: "2026-12-01"
---
## Réponse courte

Deux textes rendent l'accessibilité web obligatoire en France. L'article 47 de la loi du 11 février 2005 vise le secteur public et les entreprises dont le chiffre d'affaires atteint 250 millions d'euros. La directive européenne du 17 avril 2019, applicable depuis le 28 juin 2025, vise certains produits et services, dont la vente en ligne, sauf pour les microentreprises de moins de 10 salariés qui ne dépassent pas 2 millions d'euros de chiffre d'affaires ou de bilan. Un site vitrine sans vente en ligne d'une petite entreprise n'entre dans aucun des deux cas, mais les mêmes corrections le rendent plus lisible pour tous.

*Cet article résume les règles telles qu'elles sont présentées par le site officiel accessibilite.numerique.gouv.fr et par la FEVAD, consultés le 2 décembre 2026. Il ne remplace ni les textes ni l'avis d'un juriste : faites vérifier votre situation avant toute décision.*

## Qui est concerné en 2026 ?

Trois situations rendent l'accessibilité obligatoire : être un organisme public ou chargé d'une mission de service public, être une entreprise d'au moins 250 millions d'euros de chiffre d'affaires, ou fournir l'un des services visés par la directive européenne du 17 avril 2019, souvent appelée European Accessibility Act (EAA), dont le commerce électronique.

| Votre situation | Texte | Ce qu'il prévoit |
|---|---|---|
| Administration, collectivité, établissement public, délégataire de service public | Article 47 de la loi du 11 février 2005 | Site conforme au RGAA, déclaration d'accessibilité, schéma pluriannuel |
| Entreprise dont le chiffre d'affaires atteint 250 millions d'euros | Article 47 de la loi du 11 février 2005 | Mêmes obligations |
| Service visé par la directive européenne, dont la vente en ligne aux particuliers | Directive « Accessibilité » du 17 avril 2019, applicable depuis le 28 juin 2025 | Service accessible dans toutes ses étapes |
| Microentreprise : moins de 10 salariés, et chiffre d'affaires ou bilan de 2 millions d'euros au plus | Directive du 17 avril 2019 | Exemptée de ces nouvelles obligations |

Pour l'article 47, le seuil de 250 millions d'euros se calcule sur la moyenne du chiffre d'affaires réalisé en France sur les trois derniers exercices, d'après le site officiel de l'accessibilité numérique.

Pour la vente en ligne, la FEVAD précise que l'obligation ne s'arrête pas aux pages du site. Elle couvre aussi l'application mobile, les e-mails envoyés aux clients, la création de compte, la commande, le paiement, le suivi et les réclamations.

Votre cas ne figure pas dans ce tableau ? Un cabinet, un artisan ou une PME qui présente son activité sans vendre en ligne n'est pas visé par ces deux textes d'après les sources consultées. Les règles évoluent : faites confirmer votre situation par un juriste si vous avez un doute.

## Que demandent le RGAA et les WCAG ?

Le RGAA est le référentiel utilisé en France. Sa version en vigueur, la 4.1.2, reprend les standards internationaux WCAG 2.1 sous la forme de 106 critères vérifiables, classés en 13 thématiques : images, couleurs, formulaires, navigation, structuration de l'information, entre autres.

Les organismes soumis à l'article 47 ont trois obligations de publication. Ils publient une déclaration d'accessibilité, un schéma pluriannuel de mise en accessibilité de trois ans au plus, et le plan d'actions de l'année en cours. Leur page d'accueil affiche l'une de ces mentions : « Accessibilité : totalement conforme », « partiellement conforme » ou « non conforme ».

La logique de ces textes est donc celle d'un état des lieux sincère et d'un plan de correction, pas d'une perfection immédiate.

## Que risque-t-on en cas de non-conformité ?

Des sanctions sont prévues par les textes, et leurs montants dépendent du texte applicable et de votre situation. Nous ne les reproduisons pas ici : les chiffres qui circulent en ligne se contredisent, et un montant faux serait pire qu'une absence de montant. Consultez les textes ou un juriste pour votre cas.

L'amende n'est pas le seul coût. Un formulaire inutilisable au clavier ou un texte illisible font aussi perdre des demandes de contact.

## Que faut-il corriger en priorité sur votre site ?

Vous n'avez pas besoin de tout refaire pour progresser. Sept points reviennent le plus souvent dans un audit RGAA :

- les textes alternatifs sur toutes les images qui portent une information, et pas un `alt=""` mis par défaut ;
- le contraste entre le texte et le fond, avec un ratio de 4,5:1 minimum pour le texte courant ;
- la navigation au clavier, complète et sans piège de focus, pour les visiteurs qui n'utilisent pas de souris ;
- les formulaires : chaque champ associé à un `<label>` explicite, et des messages d'erreur clairs ;
- la structure : une hiérarchie de titres H1, H2, H3 cohérente, et des balises HTML utilisées pour leur sens, pas pour leur apparence ;
- les vidéos sous-titrées et des lecteurs multimédias utilisables au clavier ;
- la déclaration d'accessibilité, si vous y êtes soumis, publiée avec le taux de conformité et le plan d'actions.

## Comment vérifier vous-même l'accessibilité de votre site ?

Quatre vérifications gratuites donnent un premier état des lieux.

1. [WAVE](https://wave.webaim.org/) : une extension et un outil en ligne qui affichent les erreurs directement sur la page.
2. Le test au clavier : débranchez la souris et parcourez le site avec les touches Tab et Entrée. Tout ce que vous ne pouvez pas atteindre est un point de blocage.
3. Le contraste : contrôlez vos couleurs de texte avec le [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).
4. Lighthouse, dans Chrome DevTools : l'onglet « Accessibilité » donne un score et une liste de correctifs classés par priorité.

Ces outils repèrent les problèmes courants. Ils ne remplacent pas un audit RGAA complet, qui reste nécessaire pour une déclaration de conformité officielle.

## Pourquoi un widget d'accessibilité ne suffit-il pas ?

Parce qu'il ne corrige pas le code de la page. Les correctifs vendus comme des « overlays » sont des widgets JavaScript ajoutés en une ligne, souvent par-dessus un site WordPress ou Wix. Ils ne suffisent pas à obtenir une conformité RGAA réelle : ils masquent les problèmes sans les traiter à la source, et certains compliquent la navigation des personnes qui utilisent un lecteur d'écran.

Les sites codés sur mesure, en HTML sémantique, sans constructeur visuel ni thème surchargé, partent avec un avantage. La hiérarchie des titres, les formulaires et la navigation au clavier y sont prévus à la construction, pas ajoutés après coup. La même logique vaut pour la performance, comme nous l'expliquons dans notre guide des [Core Web Vitals](https://msd-media.com/blog/articles/core-web-vitals-guide-2026/) : un site propre à la base coûte moins cher à mettre en conformité qu'un site bâti sur des extensions empilées.

## L'accessibilité sert-elle aussi votre référencement ?

Oui, parce que les deux disciplines reposent sur les mêmes bases : une structure sémantique, des alternatives textuelles et une hiérarchie de titres claire. Ce que vous corrigez pour un lecteur d'écran aide aussi Google à comprendre la page. Un site accessible touche aussi un public plus large.

Le moment le moins coûteux pour traiter ces points est celui où le site se construit. Si vous préparez une [création de site web à Annecy](https://msd-media.com/creation-site-web-annecy/) ou une [refonte](https://msd-media.com/refonte-site-web-annecy/), mettez l'accessibilité dans le cahier des charges dès le cadrage. Pour un état des lieux technique de votre site actuel, voyez notre page [audit SEO à Annecy](https://msd-media.com/audit-seo-annecy/).

## Questions fréquentes

### Mon entreprise est-elle concernée par l'obligation d'accessibilité ?

Oui si vous êtes un organisme public, un délégataire de service public ou une entreprise d'au moins 250 millions d'euros de chiffre d'affaires. Oui aussi si vous fournissez un service visé par la directive européenne applicable depuis le 28 juin 2025, comme la vente en ligne aux particuliers, sauf si vous êtes une microentreprise de moins de 10 salariés ne dépassant pas 2 millions d'euros de chiffre d'affaires ou de bilan.

### Un site vitrine sans vente en ligne est-il concerné ?

D'après les sources consultées, non : un site qui présente une activité sans commande ni paiement en ligne n'est pas un service de commerce électronique, et l'article 47 ne vise les entreprises qu'à partir de 250 millions d'euros de chiffre d'affaires. Les corrections d'accessibilité restent utiles : elles servent tous vos visiteurs et votre référencement.

### Quelle est l'amende si mon site n'est pas conforme ?

Les textes prévoient des sanctions, dont le montant dépend du texte applicable et de votre situation. Nous ne donnons pas de chiffre dans cet article, faute d'avoir pu en vérifier un sur une source officielle. Un juriste ou l'autorité de contrôle de votre secteur vous donnera le montant qui vous concerne.

### Dois-je refaire tout mon site pour être conforme ?

Non. Pour les organismes soumis à l'article 47, la démarche passe par une déclaration d'accessibilité qui indique l'état réel du site et par un schéma pluriannuel de trois ans au plus, avec un plan d'actions annuel. On vous demande un état des lieux sincère et des corrections planifiées.

### Quelle est la différence entre RGAA et WCAG ?

Les WCAG (Web Content Accessibility Guidelines) sont le standard international. Le RGAA en est la déclinaison française : sa version 4.1.2 traduit ces recommandations en 106 critères vérifiables, utilisés pour les audits et les déclarations de conformité en France.

### Comment savoir si mon site est accessible sans payer d'audit ?

Testez-le avec WAVE, un outil gratuit en ligne, parcourez-le entièrement au clavier sans souris, et regardez le score de l'onglet Accessibilité de Lighthouse dans Chrome DevTools. Ces vérifications repèrent une bonne partie des problèmes courants. Elles ne remplacent pas un audit RGAA officiel pour la déclaration de conformité.

## Sources

- [Champ d'application de l'obligation d'accessibilité numérique](https://accessibilite.numerique.gouv.fr/obligations/champ-application/), accessibilite.numerique.gouv.fr
- [Déclaration d'accessibilité](https://accessibilite.numerique.gouv.fr/obligations/declaration-accessibilite/), accessibilite.numerique.gouv.fr
- [Schéma pluriannuel](https://accessibilite.numerique.gouv.fr/obligations/schema-pluriannuel/), accessibilite.numerique.gouv.fr
- [Mentions et pages obligatoires](https://accessibilite.numerique.gouv.fr/obligations/mentions-et-pages-obligatoires/), accessibilite.numerique.gouv.fr
- [RGAA : introduction à la méthode technique](https://accessibilite.numerique.gouv.fr/methode/introduction/), accessibilite.numerique.gouv.fr
- [E-commerce et accessibilité numérique : ce qui change à partir de juin 2025](https://www.fevad.com/e-commerce-et-accessibilite-numerique-ce-qui-change-a-partir-de-juin-2025/), FEVAD
