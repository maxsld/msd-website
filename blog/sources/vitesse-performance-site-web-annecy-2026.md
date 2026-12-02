---
status: "published"
title: "Vitesse d'un site web à Annecy : mesurer et corriger la lenteur"
seoTitle: "Vitesse d'un site web à Annecy : mesurer et corriger"
date: "2026-04-20"
description: "Vitesse d'un site web à Annecy : les trois mesures de Google, les outils pour tester votre site, les cinq causes de lenteur et l'ordre des corrections."
image: "https://i0.wp.com/css-tricks.com/wp-content/uploads/2020/11/css-gradient.png"
tags: ["vitesse site web", "Core Web Vitals", "performance web", "site web Annecy", "agence web Annecy", "SEO Annecy", "MSD Media"]
slug: "vitesse-performance-site-web-annecy-2026"
keyword: "vitesse site web Annecy"
updated: "2026-12-01"
---
## Réponse courte

Un site lent perd des visiteurs avant qu'ils aient lu votre offre, surtout sur mobile, et Google tient compte de la vitesse dans son classement. Pour savoir où vous en êtes, mesurez les trois Core Web Vitals : l'affichage du contenu principal (LCP, bon sous 2,5 secondes), la réactivité (INP, bon sous 200 ms) et la stabilité de la page (CLS, bon sous 0,1). Les causes les plus fréquentes sont les images trop lourdes, l'hébergement, les scripts tiers, les thèmes surchargés et l'absence de cache. Corrigez-les dans cet ordre, en commençant par les images.

## Pourquoi un site lent vous fait-il perdre des clients ?

Parce que le visiteur part avant d'avoir vu ce que vous proposez. Vous pouvez avoir un design soigné, de bons textes et un référencement local travaillé : si la page tarde à s'afficher, les demandes de contact restent rares. La cause ne se voit pas au premier regard.

La lenteur joue aussi sur la confiance. Un visiteur ne se dit pas « ce site est mal optimisé ». Il se dit « cette entreprise n'est peut-être pas sérieuse ». À Annecy, une bonne part des recherches locales se fait sur mobile : un touriste cherche un restaurant, un habitant cherche un artisan depuis son canapé. Si votre page met 8 secondes à s'ouvrir, le concurrent affiché juste en dessous n'est qu'à un geste.

Enfin, Google utilise les Core Web Vitals comme signal de classement, y compris pour des requêtes locales comme « plombier Annecy » ou « restaurant bord du lac Annecy ». La vitesse ne remplace pas un bon contenu. À contenu comparable, elle peut faire la différence.

## Quelles sont les trois mesures de vitesse retenues par Google ?

Google ne mesure pas la vitesse comme une simple durée de chargement. Il suit trois mesures, regroupées sous le nom de Core Web Vitals : le LCP, l'INP et le CLS.

| Mesure | Ce qu'elle mesure | Bon | À améliorer | Mauvais |
|---|---|---|---|---|
| LCP (Largest Contentful Paint) | L'affichage du plus grand élément visible | Moins de 2,5 s | 2,5 à 4 s | Plus de 4 s |
| INP (Interaction to Next Paint) | Le temps de réponse à un clic ou à une saisie | Moins de 200 ms | 200 à 500 ms | Plus de 500 ms |
| CLS (Cumulative Layout Shift) | Les décalages inattendus de la mise en page | Moins de 0,1 | 0,1 à 0,25 | Plus de 0,25 |

Le LCP mesure le temps nécessaire pour afficher le plus grand élément visible de la page, en général l'image du haut de page, le titre principal ou une vidéo. C'est la mesure la plus proche de ce que ressent le visiteur. Si votre image de couverture met 6 secondes à apparaître, il a déjà décroché.

L'INP, qui a remplacé le FID, mesure le temps de réponse du site quand quelqu'un clique, tape ou interagit, sur toute la durée de la visite. Un formulaire de contact qui met une seconde à réagir donne l'impression d'un outil cassé.

Le CLS mesure les décalages de mise en page : le bouton qui se déplace juste avant que vous appuyiez dessus, le texte qui saute pendant le chargement. Le problème est fréquent sur les sites qui chargent des polices ou des publicités sans leur réserver d'espace.

Notre [guide des Core Web Vitals](https://msd-media.com/blog/articles/core-web-vitals-guide-2026/) revient en détail sur chacune.

## Comment mesurer la vitesse de votre site ?

Avec trois outils gratuits, qui se complètent : un score global, le détail du chargement, puis les données réelles de vos visiteurs.

| Outil | Ce qu'il vous donne |
|---|---|
| Google PageSpeed Insights (pagespeed.web.dev) | Un score sur 100 pour mobile et ordinateur, avec le détail des trois Core Web Vitals |
| GTmetrix (gtmetrix.com) | La cascade de chargement, qui montre quelle ressource ralentit la page |
| Google Search Console | Les données réelles de vos visiteurs, par type d'appareil |

Commencez par PageSpeed Insights : entrez l'adresse de votre site et lisez le score mobile. L'outil s'appuie sur les données réelles collectées par Google Chrome auprès de vos visiteurs. Visez 90 ou plus sur mobile. C'est le score le plus difficile à obtenir, et celui qui compte le plus.

GTmetrix sert ensuite à trouver le coupable. Sa cascade de chargement montre quelle ressource retarde l'affichage, souvent une image non compressée ou un script tiers.

Dans Google Search Console, la rubrique « Expérience > Core Web Vitals » affiche les données de vos vrais visiteurs, séparées par type d'appareil. C'est la source la plus fiable pour savoir comment le site se comporte en conditions réelles.

!!outil **Testez votre site gratuitement.** Notre [audit express](https://msd-media.com/outils/audit-site/) mesure la vitesse mobile avec Google PageSpeed, vérifie le SEO de la page et sa lisibilité par les IA, puis classe les corrections par priorité.

## Qu'est-ce qui ralentit le plus souvent un site de PME ?

Cinq causes reviennent, à peu près dans cet ordre : des images non optimisées, un hébergement mutualisé d'entrée de gamme, des scripts tiers non contrôlés, un thème WordPress surchargé, et l'absence de cache ou de CDN.

### Les images non optimisées

C'est la première cause. Une photo prise au smartphone en pleine résolution pèse plusieurs mégaoctets. Chargée telle quelle, elle met de longues secondes à s'afficher sur mobile. Il faut la convertir en WebP, la redimensionner au format réel d'affichage et activer le chargement différé (`lazy loading`).

### Un hébergement mutualisé d'entrée de gamme

Sur un serveur partagé avec de nombreux autres sites, le temps de réponse du serveur (TTFB, Time to First Byte) s'allonge, avant même que le navigateur ait commencé à charger la page. Pour un site professionnel, un VPS ou une offre cloud (Vercel, Cloudflare Pages, OVH Business) est plus adapté.

### Les scripts tiers non contrôlés

Google Analytics, Facebook Pixel, Hotjar, widgets de réseaux sociaux, chatbot : chaque script tiers ajoute une requête externe. Certains sites en exécutent toute une série avant que le contenu soit visible. Chargez-les de manière asynchrone et différée.

### Les thèmes WordPress surchargés

Les thèmes polyvalents (Divi, Avada, WPBakery) chargent tout leur CSS et tout leur JavaScript sur chaque page, y compris pour les fonctions que vous n'utilisez pas. Un site construit sur mesure ou un thème minimaliste charge beaucoup moins de code.

### L'absence de cache et de CDN

Sans cache, chaque visite oblige le serveur à reconstruire la page depuis zéro. Avec un CDN (réseau de distribution de contenu), les fichiers statiques sont servis depuis un serveur proche du visiteur. Cela compte surtout pour ceux qui sont loin de votre hébergement.

## Dans quel ordre corriger un site lent ?

Commencez par les images : c'est le gain le plus important pour un effort modéré. Viennent ensuite les scripts tiers, l'hébergement, le CLS, puis les fichiers CSS et JavaScript.

| Priorité | Chantier | Ce qu'il faut faire |
|---|---|---|
| 1 | Images | Convertir en WebP, redimensionner, différer le chargement, précharger l'image principale |
| 2 | Scripts tiers | Lister, supprimer les inutiles, charger les autres en différé |
| 3 | Hébergement | Mesurer le TTFB, changer d'offre si besoin, activer un CDN |
| 4 | CLS | Fixer les dimensions des images, réserver l'espace des éléments chargés après coup |
| 5 | CSS et JavaScript | Minifier, compresser, retirer le CSS inutilisé |

Pour les images, le WebP est un format moderne plus léger que le JPEG. Redimensionnez au format d'affichage : inutile de charger une image de 2 400 pixels pour une colonne de 600. Ajoutez `loading="lazy"` aux images situées sous le premier écran, et préchargez l'image principale avec `<link rel="preload">` pour améliorer le LCP.

Pour les scripts tiers, une extension Chrome comme « What Runs » en dresse la liste en quelques secondes. Supprimez ceux qui ne servent pas, chargez les autres en `defer` ou `async`, et ne lancez les scripts d'analyse et de marketing qu'après la première interaction du visiteur.

Pour l'hébergement, GTmetrix affiche votre TTFB. S'il est élevé, passez à une offre cloud ou à un VPS, et activez un CDN. La version gratuite de Cloudflare suffit pour la plupart des PME.

Pour le CLS, indiquez `width` et `height` sur toutes les images dans le HTML, réservez l'espace des polices et des publicités, et n'injectez rien au-dessus du contenu pendant le chargement.

Pour le CSS et le JavaScript, activez la minification, qui retire espaces et commentaires, puis la compression Gzip ou Brotli sur le serveur. Un outil comme PurgeCSS élimine le CSS inutilisé.

Ces corrections ont une limite. Si la lenteur vient de la structure du site, par exemple un thème surchargé et des extensions empilées, elles améliorent le score sans régler le fond.

## Ce que ces corrections ont donné sur deux de nos projets

Chaque projet a ses propres mesures, publiées sur sa page de réalisation. En voici deux.

| Projet | Avant | Après |
|---|---|---|
| Aristoï Academia (Nice) | PageSpeed mobile 74/100, LCP mobile 14,4 s, page de 31,9 Mo, 18 requêtes tierces | PageSpeed mobile 98/100, LCP mobile 1,5 s, page de 0,61 Mo, 0 requête tierce |
| Laurence Daien Maestripieri (Annecy) | PageSpeed mobile 54/100, ordinateur 70/100, chargement d'environ 18 s | PageSpeed mobile 82/100, ordinateur 99/100, page utilisable en 4,9 s sur mobile et 1,0 s sur ordinateur |

Pour [Aristoï Academia](https://msd-media.com/realisations/aristoi-academia/), les mesures datent du 28 novembre 2026 et la méthode est décrite sur la page. Le poids de la page est passé de 31,9 Mo à 0,61 Mo et les requêtes tierces de 18 à 0 : ce sont les deux premiers chantiers du tableau précédent.

Pour [Laurence Daien Maestripieri](https://msd-media.com/realisations/laurence-daien-maestripieri/), le chargement initial venait surtout des images. Les mesures après intervention datent du 28 novembre 2026. Le score mobile, à 82/100, reste en dessous du score ordinateur : c'est sur mobile que les derniers points sont les plus durs à gagner.

Si votre site est lent par construction, mieux vaut parfois le reconstruire que multiplier les rustines. Notre page [création de site web à Annecy](https://msd-media.com/creation-site-web-annecy/) décrit comment nous procédons.

## Questions fréquentes

### Un site WordPress peut-il atteindre 90/100 sur PageSpeed ?

Oui, avec les bonnes optimisations, mais c'est plus difficile qu'avec un site sur mesure. Il faut un plugin de cache (WP Rocket, LiteSpeed Cache) et un outil d'optimisation des images (ShortPixel, Imagify). Un thème léger comme GeneratePress ou Kadence remplace avantageusement un constructeur visuel lourd.

### Combien coûte une optimisation de la vitesse d'un site ?

Sur le marché, un audit suivi d'une optimisation ciblée d'un site existant coûte généralement entre 300 € et 800 € selon la complexité. Une refonte complète axée sur la performance se situe entre 1 500 € et 3 500 €. Pour juger du retour, estimez ce que vaut une demande de contact pour vous et combien une page plus rapide vous en ferait gagner.

### La vitesse d'un site joue-t-elle sur le référencement local à Annecy ?

Oui. Google utilise les Core Web Vitals comme signal de classement pour tous les types de pages, y compris dans les résultats locaux. À contenu et popularité comparables, le site qui a les meilleures mesures peut prendre l'avantage.

### Quelle différence entre vitesse perçue et vitesse réelle ?

La vitesse perçue est ce que ressent l'utilisateur. Un site peut mettre 3 secondes à charger entièrement et sembler rapide si son contenu principal (LCP) s'affiche en 1,2 seconde. À l'inverse, une page chargée en 1 seconde mais dont les éléments bougent (CLS élevé) paraît lente et peu professionnelle.

### Comment tester gratuitement la vitesse de mon site ?

Entrez son adresse dans Google PageSpeed Insights pour obtenir un score sur 100 et les trois Core Web Vitals, sur mobile et sur ordinateur. Complétez avec GTmetrix pour voir quelle ressource ralentit la page, puis avec Google Search Console pour les données de vos vrais visiteurs. Regardez d'abord le score mobile.
