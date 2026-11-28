# Cibles de prospection de MSD Media

Décidé par Maxens le 2026-11-29. Référence de l'agent `chercheur-prospects` et du `redacteur-prospection`. Ce fichier ne contient aucune donnée de prospect (dépôt public) : les prospects vivent dans le CRM (MSD Dashboard, onglet Prospection). Seul Maxens change l'ordre des segments ; le chef commercial propose un changement dans le bilan mensuel, chiffres à l'appui.

## Pourquoi cette cible

Campagne d'octobre 2026 (CRM) : 14 e-mails à des cabinets de santé d'Annecy (dentistes, orthodontistes, chirurgiens, dermatologue) avec un constat technique sur leur site, puis une relance : 2 « STOP », 1 répondeur qui renvoie au téléphone, 0 réponse positive. Trois leçons :
1. Un constat technique (textes alternatifs, WebP, titre) ne parle pas à un médecin. La conformité de sa communication et les patients qu'il choisit, oui.
2. Les dentistes conventionnés et les généralistes ont plus de patients qu'ils n'en peuvent recevoir : pas de raison d'acheter un site.
3. Les adresses sont des secrétariats qui filtrent : le message doit être lisible par la secrétaire et assez précis pour qu'elle le transmette.

## Segments, dans l'ordre

| Ordre | Segment | Qui exactement | Pourquoi ils achètent | Preuve à citer (`OFFRES.md`) | Canal |
|---|---|---|---|---|---|
| **A** | Médecine et chirurgie esthétiques | Médecins esthétiques, chirurgiens plasticiens (cabinet ou clinique privée), en France, à Genève et en Suisse romande, en Belgique francophone, à Monaco, au Luxembourg | Actes non remboursés, forte concurrence locale : ils cherchent des patients précis, ont du budget, et la règle de publicité les inquiète | Merz Aesthetics (RADIESSE, Ultherapy Prime) | E-mail |
| **B** | Laboratoires et fabricants de produits d'esthétique médicale | Responsables marketing, chefs de produit, communication (fabricants d'injectables, de dispositifs, de dermocosmétique médicale ; exemples de types : Teoxane, Vivacy, Galderma, Fillmed, Croma) | Lancements de produits, pages par produit, circuit de validation réglementaire : MSD Care Marque | Merz Aesthetics, exactement le même cas | LinkedIn, envoyé par Maxens |
| **C** | Santé à actes choisis | Implantologie, orthodontie adulte (aligneurs), centres laser, dermatologie esthétique, médecine de la longévité | Actes peu ou pas remboursés, patients à convaincre, règles à respecter | Merz ; HairTattoo pour le soin | E-mail |
| **D** | Startups et consultants | Annuaire French Tech Alpes, consultants et formateurs indépendants (comme les fiches du 24/11/2026 dans le CRM) | Le produit principal : une landing qui fait réserver un appel | Nation Startup, Agence 3XL, coachs | E-mail |

**Exclus** : généralistes, dentistes sans activité esthétique ni implantologie, kinés, pharmacies ; tout cabinet dont le site a été refait il y a moins de 12 mois et tient la route ; toute personne déjà dans le CRM (même nom, même e-mail ou même domaine) ; tout prospect « Perdu » ou noté NE PLUS CONTACTER ; les zones hors liste (Allemagne comprise : pas de contenu en allemand).

**Lot de 5** (mardi et jeudi) : 3 du segment A, 1 du segment B le mardi et du segment C le jeudi, 1 du segment D. Si un segment n'a pas assez de bons candidats (note sous 60), on complète avec le segment A, jamais avec un candidat faible.

**Zones** : une zone par lot pour le segment A, en tournant, pour ne pas écrire deux semaines de suite à trois chirurgiens du même quartier : Paris ouest (8e, 16e, 17e, Neuilly), Lyon, Genève et Lausanne, Nice et Monaco, Bordeaux, Marseille et Aix, Bruxelles, Toulouse, Lille, Montpellier, Annecy et Chambéry, Strasbourg, Nantes et Rennes, Luxembourg. La zone de chaque lot est notée (sans aucun nom) dans le journal de prospection de `ventes-pilot/journal.md`.

## Sources autorisées

- **Annuaire Santé** de l'Agence du numérique en santé (données publiques des professionnels de santé, licence ouverte) : nom, spécialité exacte, adresse d'exercice. Recherche web `site:annuaire.sante.fr` ou fiche publique.
- **Le site du praticien ou de l'entreprise** (accueil, contact, mentions légales, et quelques pages publiques au plus).
- **La recherche Google** « acte + ville » (par exemple « injections acide hyaluronique Lyon ») pour voir qui est visible et qui ne l'est pas.
- Annuaires publics des sociétés savantes et syndicats (SOFCEP, SNCPRE, SFME) en lecture, et l'annuaire French Tech Alpes pour le segment D.
- Pour le segment B : le site du fabricant, la presse professionnelle, et le profil LinkedIn public trouvé par une recherche web (jamais de navigation automatisée dans LinkedIn).

**Interdits** : deviner une adresse e-mail (motif prénom.nom@…) ; utiliser une adresse qui n'est pas publiée par la personne ou sa structure ; aspirer Doctolib, PagesJaunes ou Google Maps ; automatiser LinkedIn ; acheter un fichier. Chaque prospect a dans ses notes **l'origine de son adresse** (« e-mail publié sur la page contact de son site, relevé le JJ/MM/AAAA ») : c'est ce que le RGPD demande pour une prospection B2B fondée sur l'intérêt légitime.

## Grille de notation (sur 100)

Seuls les prospects notés **60 ou plus** entrent dans le CRM. La note et son détail vont dans les notes du prospect.

| Bloc | Critère | Points |
|---|---|---|
| **Segment** (un seul) | A ou B | 30 |
| | C | 20 |
| | D | 15 |
| **Besoin** (35 au plus) | Communication qui pose question au regard des règles de publicité de sa profession : avant/après, témoignages de patients, superlatifs (« le meilleur », « n°1 »), prix promotionnels, promesse de résultat | 15 |
| | Site daté : copyright de plus de 2 ans, affichage mobile cassé, thème générique, page unique interminable | 10 |
| | Pas de prise de rendez-vous en ligne ni d'appel à l'action clair en haut de page | 5 |
| | Absent de la première page Google sur « acte principal + ville » alors que des concurrents directs y sont | 5 |
| | Mobile lent (PageSpeed Insights mobile sous 50) | 5 |
| **Budget** (20 au plus) | Clinique privée, plusieurs praticiens ou plusieurs cabinets | 10 |
| | Publicité en cours (Google Ads, Meta) ou compte Instagram actif | 5 |
| | Actes haut de gamme non remboursés mis en avant | 5 |
| **Preuve** (15 au plus) | Utilise un produit pour lequel MSD Media a fait la page du fabricant (RADIESSE, Ultherapy) | 15 |
| | Métier qui a une étude de cas dans `OFFRES.md` | 10 |
| **Malus** | Site visiblement refait cette année par une agence spécialisée santé | −20 |
| | Seule adresse trouvée : un secrétariat qui dit ne pas lire les e-mails | passer en « À APPELER », pas d'e-mail |

Pour le segment D, le bloc « Besoin » remplace la conformité par un problème concret et visible du site (lien de contact cassé, navigation qui ne mène nulle part, page Notion à la place d'un site, aucun appel à l'action), à 15 points.

## L'angle : l'étude de conformité

Le premier message ne vend rien. Il dit que Maxens mène une **étude sur les sites de médecine esthétique** (et de santé à actes choisis) face aux règles de publicité, qu'il a regardé le site du destinataire, et donne 2 constats précis. L'étude est réelle : chaque audit ajoute une ligne anonyme aux totaux de `ventes-pilot/ETUDE-CONFORMITE.md`, que l'agence SEO publiera en article de données agrégées (décision de Maxens du 2026-11-29). **Aucun nom de praticien ni de site** n'apparaît jamais dans l'étude publiée.

Règles de l'angle :
- On ne dit jamais qu'un site est « illégal » ni « non conforme » : on écrit qu'un élément « peut poser question au regard de » la règle, et on cite la règle telle que l'explique une page de msd-media.com (`/site-web-medecine-esthetique/`, `/blog/articles/site-internet-medecine-esthetique-ce-qui-est-autorise/`, `/blog/articles/publicite-chirurgie-esthetique-decret-2026/`, `/site-web-dentiste/`, `/site-web-dermatologue/`) ou un texte officiel lu sur Légifrance ou le site de l'Ordre.
- Pour la Suisse et la Belgique, les règles françaises ne s'appliquent pas : on parle seulement de visibilité, de clarté et de patients, sans conformité.
- Le segment D n'a pas d'angle conformité : un constat concret sur le site et la landing en 21 jours.
- L'appel à l'action demande une réponse en un mot : « Voulez-vous que je vous envoie la grille complète de votre site ? (une page, gratuite) ». Si la personne dit oui, le chef commercial fait préparer la grille et la dépose en brouillon pour Maxens.

## Objets

Idée de Maxens (2026-11-29) : un objet court qui accroche comme une alerte (« facture en retard » pour un logiciel de facturation), ici sur *son* site. Objet préféré de Maxens : **« Site cassé »**, quand le constat le justifie. Règle absolue : **l'objet doit être vrai pour ce prospect**, tiré d'un constat vérifié de sa fiche. Jamais d'objet qui imite une alerte de sécurité ou d'hébergeur (« hébergement corrompu », « site piraté ») sans preuve vue de ses propres yeux : c'est ce qui fait classer un message en spam ou en hameçonnage. Jamais de faux « Re: », jamais d'objet qui imite l'Ordre, une plainte, une facture ou une relation existante. 2 à 5 mots, minuscules sauf noms propres, pas de point d'exclamation.

| Constat de la fiche | Modèles d'objets |
|---|---|
| Lien, formulaire ou menu qui ne marche pas | « Site cassé » · « Votre formulaire ne part pas » · « Lien contact cassé » · « Votre menu tourne en rond » |
| Site suspendu chez l'hébergeur, page d'erreur du serveur, certificat de sécurité expiré (alerte « non sécurisé » du navigateur) | « Site cassé » · « Votre site est hors ligne » · « Certificat expiré sur votre site » |
| Avant/après, témoignages, superlatifs | « Vos avant/après » · « Avant/après sur votre site » · « Témoignages patients, votre site » · « Votre page <acte> » |
| Absent de Google sur « acte + ville » | « Introuvable sur « <acte> <ville> » » · « <Acte> à <ville> : page 3 » · « Vos patients ne vous trouvent pas » |
| Pas de prise de rendez-vous en ligne | « Pas de rendez-vous en ligne ? » · « Vos patients appellent à 22 h » |
| Mobile lent ou cassé | « Votre site sur mobile » · « 9 secondes sur mobile » (le vrai chiffre mesuré) |
| Utilise RADIESSE ou Ultherapy | « RADIESSE sur votre site » · « Ultherapy : votre page » |
| Angle étude, sans constat dominant | « Votre site dans mon étude » · « Étude : votre site » |

Le chef commercial note dans le CRM quel modèle a servi (`append_note` : « objet : modèle « Site cassé » »), pour que l'analyste ventes compare les taux de réponse par objet chaque mois et retire ceux qui ne marchent pas.
