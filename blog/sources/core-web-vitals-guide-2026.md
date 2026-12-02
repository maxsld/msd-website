---
status: "published"
title: "Core Web Vitals 2026 : seuils LCP, INP, CLS et corrections"
seoTitle: "Core Web Vitals 2026 : seuils LCP, INP, CLS et corrections"
date: "2026-07-11"
description: "Core Web Vitals : ce que mesurent le LCP, l'INP et le CLS, les seuils à atteindre, les outils gratuits pour se tester et les corrections à faire d'abord."
image: "https://msd-media.com/assets/img/stock/photo-1551288049-bebda4e38f71.webp"
tags: ["core web vitals", "vitesse site web", "LCP", "INP", "CLS", "performance web", "SEO", "MSD Media"]
slug: "core-web-vitals-guide-2026"
keyword: "core web vitals"
updated: "2026-12-01"
---
## Réponse courte

Les Core Web Vitals sont les trois mesures par lesquelles Google évalue l'expérience réelle des visiteurs d'un site : le LCP (vitesse d'affichage, bon jusqu'à 2,5 secondes), l'INP (réactivité, bon jusqu'à 200 millisecondes) et le CLS (stabilité visuelle, bon jusqu'à 0,1). Ils comptent pour le classement, avec un poids modéré : le contenu reste prioritaire. Un mauvais score a presque toujours les mêmes causes : images trop lourdes, scripts inutiles, polices mal chargées, éléments qui bougent pendant le chargement. Tout se mesure sur mobile, à partir des données de vos vrais visiteurs.

## Que mesurent les Core Web Vitals ?

Ils mesurent trois moments de la visite : l'affichage de la page, sa réaction quand on agit dessus et sa stabilité pendant le chargement. Chaque mesure a un seuil « bon » fixé par Google.

### LCP (Largest Contentful Paint) : la vitesse d'affichage

Le LCP mesure le temps nécessaire pour afficher le plus gros élément visible de la page, en général l'image principale ou le titre. C'est le moment où le visiteur a l'impression que la page est chargée.

| Verdict | Seuil |
|---|---|
| Bon | ≤ 2,5 secondes |
| À améliorer | 2,5 à 4 secondes |
| Mauvais | > 4 secondes |

Les causes habituelles d'un mauvais LCP : des images trop lourdes (une photo de 3 Mo en tête de page), un serveur lent, des scripts qui bloquent l'affichage, des polices web chargées en cascade.

### INP (Interaction to Next Paint) : la réactivité

L'INP mesure le délai entre une action du visiteur (clic, saisie, appui sur l'écran) et la réponse visible de la page. Il a remplacé le FID en mars 2024. C'est la mesure la plus difficile à réussir, parce qu'elle porte sur toutes les interactions de la visite, et plus seulement sur la première.

| Verdict | Seuil |
|---|---|
| Bon | ≤ 200 ms |
| À améliorer | 200 à 500 ms |
| Mauvais | > 500 ms |

Le coupable est presque toujours l'excès de JavaScript. Chaque script de suivi, widget de chat, carrousel ou pop-up donne du travail au navigateur. Les sites montés avec un constructeur visuel chargé d'extensions sont les premiers touchés.

### CLS (Cumulative Layout Shift) : la stabilité visuelle

Le CLS mesure les déplacements inattendus des éléments pendant le chargement. Vous alliez cliquer sur un bouton, une bannière apparaît, et vous cliquez sur une publicité : c'est ce phénomène qui est noté.

| Verdict | Seuil |
|---|---|
| Bon | ≤ 0,1 |
| À améliorer | 0,1 à 0,25 |
| Mauvais | > 0,25 |

Les causes principales : des images sans dimensions déclarées, des polices qui modifient la mise en page en se chargeant, des bannières et des contenus intégrés qui s'insèrent après coup.

## Pourquoi les Core Web Vitals comptent-ils en 2026 ?

Ils comptent pour trois publics : Google, vos visiteurs et les robots des IA.

Pour Google, les Core Web Vitals sont un signal de classement confirmé. Son poids est modéré, le contenu et la pertinence passent d'abord. À contenu équivalent, la page la plus rapide a l'avantage. La vitesse joue aussi sur l'exploration : un site lent est parcouru moins souvent.

Pour vos visiteurs, l'effet est plus direct. Plus une page tarde à s'afficher, plus ils repartent avant d'avoir vu votre offre. L'étude de Google et Deloitte « Milliseconds Make Millions » (2020) a relié de très petits gains de temps de chargement à une hausse des conversions sur les sites analysés. Notre article sur la [vitesse d'un site web](https://msd-media.com/blog/articles/vitesse-performance-site-web-annecy-2026/) revient sur ce que la lenteur coûte. Si votre site convertit mal, c'est l'une des premières pistes à examiner, parmi celles de notre article [pourquoi votre site ne convertit pas](https://msd-media.com/blog/articles/pourquoi-site-web-ne-convertit-pas-2026/).

Pour les IA, la logique est la même que pour Google. Les robots de ChatGPT, de Perplexity et des AI Overviews ne passent qu'un temps limité sur chaque site. Un site rapide et techniquement propre est mieux exploré, donc plus susceptible d'être cité. La vitesse ne suffit pas à elle seule : les autres conditions sont décrites dans notre article [comment apparaître dans ChatGPT et Perplexity](https://msd-media.com/blog/articles/apparaitre-chatgpt-perplexity-google-ia/).

## Comment mesurer vos Core Web Vitals ?

Trois outils gratuits suffisent, tous fournis par Google.

1. [PageSpeed Insights](https://pagespeed.web.dev/) est l'outil de référence. Vous entrez votre adresse, il affiche les données réelles de vos visiteurs (si le trafic est suffisant) et un diagnostic de laboratoire avec la liste des problèmes.
2. Google Search Console, rapport « Signaux Web essentiels », donne la vue d'ensemble : toutes vos pages, regroupées par problème. C'est le rapport à consulter pour suivre l'ensemble du site.
3. Chrome DevTools, onglet Performance, sert au diagnostic fin, notamment pour l'INP.

Le piège classique consiste à tester depuis un bon ordinateur relié à la fibre. Google évalue vos pages sur mobile, avec une connexion moyenne. C'est donc la colonne « Mobile » de PageSpeed Insights qu'il faut regarder.

Distinguez aussi les données de laboratoire et les données de terrain. Les premières viennent d'un test instantané, que vous pouvez refaire à volonté. Les secondes viennent de vos vrais visiteurs, sur 28 jours, et sont collectées dans le rapport CrUX. C'est le terrain qui compte pour le classement. Un bon score de laboratoire avec un mauvais terrain signifie que vos visiteurs naviguent dans des conditions plus difficiles que celles de votre test.

Côté score PageSpeed, visez 90/100 ou plus sur mobile pour un site vitrine ou une landing page. Entre 50 et 89, des optimisations ciblées s'imposent. Sous 50, le problème vient en général de la construction du site (thème surchargé, hébergement inadapté), et une refonte technique coûte souvent moins cher qu'une série de correctifs.

!!outil **Testez votre site gratuitement.** Notre [audit express](https://msd-media.com/outils/audit-site/) mesure la vitesse mobile avec Google PageSpeed, vérifie le SEO de la page et sa lisibilité par les IA, puis classe les corrections par priorité.

## Comment passer au vert, mesure par mesure ?

Commencez par la mesure qui est dans le rouge, et par sa cause la plus fréquente.

| Mesure | Seuil « bon » | Cause la plus fréquente | Première correction |
|---|---|---|---|
| LCP | ≤ 2,5 s | Image principale trop lourde | La convertir en WebP ou AVIF et la précharger |
| INP | ≤ 200 ms | Trop de JavaScript | Supprimer les scripts tiers inutiles |
| CLS | ≤ 0,1 | Images sans dimensions déclarées | Déclarer `width` et `height` sur chaque image et vidéo |

### Améliorer le LCP

- Compressez et convertissez les images en WebP ou AVIF. Une photo perd l'essentiel de son poids sans différence visible.
- Préchargez l'image principale avec `fetchpriority="high"` et différez les images situées plus bas dans la page avec `loading="lazy"`.
- Réduisez le temps de réponse du serveur : un hébergement de qualité et un CDN.
- Éliminez les scripts bloquants : tout JavaScript non indispensable passe en `defer`.

### Améliorer l'INP

- Supprimez les scripts inutiles. Listez tous vos scripts tiers et justifiez chacun : ceux qui ne servent plus partent.
- Chargez les outils de suivi après le consentement et en différé, hors du chemin critique.
- Découpez les longues tâches JavaScript, pour que le navigateur puisse répondre aux interactions entre deux tâches.

### Améliorer le CLS

- Déclarez les dimensions de toutes les images et vidéos (`width` et `height`) : le navigateur réserve la place avant le chargement.
- Réservez l'espace des bannières et des contenus intégrés avant qu'ils n'arrivent.
- Chargez les polices avec `font-display: swap` et préchargez les fichiers de polices indispensables.

## Pourquoi les sites à constructeur de pages ont-ils de mauvais scores ?

Parce que chaque extension ajoutée pour gagner du temps se paie en performance. Les sites construits sur un thème WordPress générique avec un constructeur de pages (Elementor, Divi) cumulent souvent beaucoup de scripts tiers, des pages lourdes et des scores mobiles faibles. Cela ne tient pas à l'outil lui-même : c'est la façon de construire qui pèse, et elle se corrige.

C'est la raison pour laquelle nous codons nos sites sur mesure, sans constructeur visuel ni CMS lourd de type WordPress. La [création d'un site internet](https://msd-media.com/creation-site-web-annecy/) chez nous intègre la vitesse dès le développement.

Un exemple mesuré, sur un site que nous avions nous-mêmes conçu : celui d'Aristoï Academia, cabinet de conseil à Nice. En novembre 2026, nous l'avons entièrement optimisé sans changer ni le texte ni le design. Le score PageSpeed mobile est passé de 74 à 98/100, le LCP mobile de 14,4 s à 1,5 s, le poids de la page de 31,9 Mo à 0,61 Mo, et les requêtes vers des services tiers de 18 à 0. Les mesures datent du 28 novembre 2026 et la méthode figure sur la page de la [réalisation Aristoï Academia](https://msd-media.com/realisations/aristoi-academia/). L'essentiel du poids venait de deux vidéos d'arrière-plan : une cause du même type que celles décrites plus haut.

Ce score est celui d'un projet précis. Nous ne promettons pas un chiffre identique sur tous les sites.

## Questions fréquentes

### Que sont les Core Web Vitals de Google ?

Ce sont trois mesures de l'expérience des visiteurs : le LCP (vitesse d'affichage du contenu principal, seuil de 2,5 s), l'INP (réactivité aux interactions, seuil de 200 ms) et le CLS (stabilité visuelle, seuil de 0,1). Google les intègre à son algorithme de classement et les mesure sur les visiteurs réels, dans le rapport CrUX.

### Les Core Web Vitals influencent-ils vraiment le référencement ?

Oui. Google confirme qu'ils font partie des signaux de classement, avec un poids modéré : le contenu et la pertinence restent prioritaires. Leur effet indirect pèse davantage, car un site lent fait fuir des visiteurs et réduit les conversions.

### Quel outil utiliser pour suivre ses Core Web Vitals ?

PageSpeed Insights pour tester une page et voir les données réelles de ses visiteurs, et le rapport « Signaux Web essentiels » de Google Search Console pour suivre toutes les pages du site. Les deux sont gratuits. Chrome DevTools complète l'ensemble pour un diagnostic précis de l'INP.

### Comment améliorer son LCP rapidement ?

Trois actions donnent le plus de résultat pour le moins d'effort : compresser l'image principale en WebP, la précharger avec fetchpriority="high" et passer les scripts non indispensables en defer. Sur la plupart des sites, l'image de tête non optimisée est la première cause d'un mauvais LCP.

### Pourquoi mon score est-il bon sur ordinateur mais mauvais sur mobile ?

Sur mobile, PageSpeed Insights simule un appareil de milieu de gamme avec une connexion 4G lente, des conditions bien plus dures qu'un ordinateur relié à la fibre. Comme Google indexe d'abord la version mobile, c'est ce score qui compte pour le référencement. Un écart important signale presque toujours trop de JavaScript et des images non optimisées.

### Elementor est-il mauvais pour le SEO ?

Pas par nature. Le problème vient de ce que l'on empile : un thème générique, un constructeur de pages comme Elementor et de nombreuses extensions ajoutent du JavaScript et du poids, ce qui dégrade surtout l'INP et le LCP. Cela se corrige en retirant les scripts et les extensions inutiles, ou en reconstruisant le site sur une base plus légère.

## Sources

- [PageSpeed Insights](https://pagespeed.web.dev/) : outil de mesure de Google, données de terrain et de laboratoire
- Google et Deloitte, « Milliseconds Make Millions », 2020 : étude sur le lien entre temps de chargement et conversions
- [Réalisation Aristoï Academia](https://msd-media.com/realisations/aristoi-academia/) : mesures avant et après, avec la méthode
