# Outils de l'agence SEO

Deux boîtes à outils complètent les relevés du lundi (`seo-pilot/data/`). Elles servent à mieux décider, jamais à faire plus de modifications : les plafonds de `PROMPT.md` et les règles de `RULES.md` ne changent pas.

## 1. Skills Claude SEO (gratuits, dans `.claude/skills/seo*`)

Méthodes d'audit et d'analyse (source : claude-seo, licence MIT). Un agent les charge avec l'outil `Skill`, puis applique la méthode au fichier ou à la page qu'on lui a confiée.

| Skill | Pour quoi | Qui |
|---|---|---|
| `seo-technical` | Audit technique (exploration, indexation, sécurité, Core Web Vitals, rendu JS) | `technicien` |
| `seo-schema` | Vérifier et écrire le JSON-LD | `technicien`, `specialiste-ia`, `redacteur-integrateur` |
| `seo-sitemap` | Contrôle du `sitemap.xml` | `technicien` |
| `seo-hreflang` | Cohérence des pages `/en/` et des hreflang | `technicien` |
| `seo-images` | Textes alternatifs, poids, formats, CLS | `technicien` |
| `seo-geo` | Visibilité dans les réponses IA, passages citables, `llms.txt` | `specialiste-ia` |
| `seo-sxo` | Lire la page de résultats à l'envers : type de page attendu par Google, persona | `analyste-concurrence`, `specialiste-conversion` |
| `seo-page` | Analyse complète d'une seule page | `analyste-concurrence`, `relecteur-qualite` |
| `seo-content` | Qualité et E-E-A-T, contenu mince, lisibilité | `relecteur-qualite`, `responsable-editorial` |
| `seo-content-brief` | Brief d'article avec longueur par section | `responsable-editorial` |
| `seo-cluster` | Regrouper des mots-clés et le maillage hub / satellites | `responsable-editorial` (revue éditoriale) |
| `seo-local` | SEO local, fiche Google, cohérence NAP | `specialiste-ia` (audit d'entité) |
| `seo-drift` | Comparer les éléments SEO d'une page avant / après | `relecteur-qualite` |

Leurs scripts Python sont dans **`.claude/skills/seo/scripts/`** (pas dans `scripts/` du site). Avant le premier script du passage : `pip install -q requests beautifulsoup4 lxml validators trafilatura`. Les scripts qui demandent des identifiants Google, DataForSEO, Moz ou Bing ne marchent pas ici : on ne les lance pas (la Search Console arrive déjà par le relevé du lundi). Ces skills sont des outils : on ne les modifie jamais, comme tout le dossier `.claude/`.

## 2. OpenSEO (offre Pro payée par Maxens depuis le 2026-12-12, connecteur MCP « OpenSEO »)

OpenSEO (openseo.so, alternative à Semrush et Ahrefs) donne des données que le relevé n'a pas : volumes et difficulté des mots-clés, pages de résultats Google réelles, mots-clés des concurrents, backlinks, classements Google Maps et visibilité dans les IA. Méthodes dans `.claude/skills/openseo-*` (licence MIT).

**Seul le chef de projet appelle OpenSEO** (les sous-agents n'ont pas le connecteur). Il passe les chiffres utiles dans le brief de l'agent concerné, en citant « OpenSEO, AAAA-MM-JJ ». Si les outils OpenSEO sont absents ou refusent l'accès, on continue sans eux, comme avant, et on l'écrit en une ligne dans le journal (pas dans le rapport Telegram).

**Consigne de Maxens (2026-12-12) : OpenSEO est l'outil principal de l'agence, à utiliser au maximum.** Chaque décision de page (quoi changer, pour quelle requête, contre quel concurrent) part d'une donnée OpenSEO de la semaine : page de résultats réelle en France ou à Annecy, volume et difficulté, mots-clés et liens des concurrents. Search Console reste la source des clics et impressions. Le budget du mois est fait pour être dépensé en entier, utilement : un mois qui finit avec du budget intact est un mois sous-exploité.

### Chaque lundi (en plus de la lecture gratuite des suivis)
0. **Lire les suivis** (gratuit) : positions France et Annecy, carte Google, visibilité IA, avec l'évolution depuis la semaine précédente (`get_rank_history`). Toute requête cible qui chute de plus de 5 places est diagnostiquée dans le passage.
1. **Article de la semaine** (`openseo-keyword-research`) : volume, difficulté, intention et page de résultats de la requête du brief, plus 5 variantes au plus. Donne-les au `responsable-editorial` avant qu'il rédige. Une requête à volume nul et sans intérêt commercial : il change d'angle.
2. **Pages choisies** (`openseo-competitor-analysis` et `get_serp_results` en France ou à Annecy, chaque page modifiée de la semaine) : qui se classe en tête sur la requête visée et ce qu'ils ont de plus. Donne-le à l'`analyste-concurrence`, qui le croise avec sa recherche web.

### Le 1er lundi du mois, en plus (au plus 4 analyses à crédits)
3. **Paysage concurrentiel** (`openseo-competitive-landscape`) : agences qui prennent nos requêtes santé et Annecy, et les écarts de mots-clés. Va à la revue éditoriale du `responsable-editorial`.
4. **Backlinks** (`openseo-link-prospecting`) : nos domaines référents face à 2 concurrents, et 5 pistes de liens au plus. Une piste utile devient l'action « À toi » du mois (Maxens agit hors site, l'agence ne fait aucun netlinking).
5. **Visibilité IA** (`openseo-ai-visibility-audit`) : mentions et citations de MSD Media face aux concurrents. Va au `specialiste-ia`, en complément du relevé manuel de `IA-CITATIONS.md` (on ne compare que des relevés faits de la même façon).
6. **Local** (`openseo-local-seo`) : position dans Google Maps sur « agence web Annecy » et « création site internet Annecy ». Va au `specialiste-ia` pour l'audit d'entité.

### Garde-fous de dépense
- **Maxens a pris l'offre Pro (30 $ par mois, 36 $ d'utilisation incluse) le 2026-12-12, pour un mois d'essai.** Le 2027-01-09, il décide de passer à Base (10 $ par mois) ou de garder Pro, selon la consommation réelle : chaque passage doit donc noter ce qu'il a dépensé. L'utilisation incluse repart à zéro à chaque renouvellement (vers le 12 du mois) et ne se reporte pas. L'agence n'achète jamais de crédits, ne change jamais d'offre, n'active jamais la recharge automatique, n'ouvre jamais de lien de facturation et ne propose pas à Maxens d'acheter plus.
- **Si le solde lu au début du passage est encore de 1 crédit ou presque**, l'abonnement n'est pas actif : continue sans OpenSEO, comme avant (recherche web et relevé du lundi), et note-le en une ligne dans le journal.
- **Budget du mois** : le solde lu par le premier passage après le renouvellement (ou, pour décembre 2026, par le passage du 2026-12-14) est le budget B du mois. Note-le dans le journal (`OpenSEO : budget du mois <B> crédits`).
- Au début du passage, lis le solde avec `whoami` (gratuit). Les outils qui disent « Uses no credits » sont toujours permis.
- Avant chaque appel à crédits, lis le coût estimé que renvoie OpenSEO quand l'outil le donne. **Tout le budget du mois est à utiliser (décision de Maxens du 2026-12-12) : les crédits non dépensés sont perdus au renouvellement.** Seule réserve : le coût des suivis programmés jusqu'au renouvellement (environ 900 crédits par semaine : positions France 146 et Annecy 116, carte environ 90, IA environ 550), sinon ils s'arrêtent et on perd les mesures de la semaine. Calcul au début de chaque passage : **disponible = solde − 900 × semaines restantes avant le renouvellement (vers le 12 du mois) ; plafond du passage = disponible ÷ lundis restants avant le renouvellement, celui-ci compris.** Le dernier lundi avant le renouvellement peut donc dépenser tout le disponible. Jamais plus de 2 000 crédits en un seul appel ou lot (règle d'OpenSEO : au-delà, il faut l'accord de Maxens, absent pendant le passage). Suivis programmés mis en place le 2026-12-12 avec l'accord de Maxens (positions France et Annecy chaque dimanche, carte Google chaque samedi, visibilité IA chaque dimanche, environ 4 $ par mois au total, détail dans `consignes-2026-12-14.md`) : leur lecture est gratuite, ne les relance pas à la main et n'en crée pas d'autres sans demander à Maxens. Au-delà, ou si le solde est épuisé, tu t'arrêtes, tu continues sans OpenSEO et tu le notes en une ligne dans le journal (pas dans le rapport Telegram).
- Pas de nouveau suivi récurrent (nouveau suivi de positions, de prompts IA, audit planifié) : ça facture chaque semaine. Exception autorisée par Maxens : **ajouter des requêtes aux deux suivis de positions existants** (quand une page vise une nouvelle requête, 10 ajouts par mois au plus, environ 8 crédits par requête et par semaine) et en retirer celles qui ne servent plus. Note chaque ajout dans le journal.
- Chaque passage qui dépense ajoute un résumé au journal de recherche du projet OpenSEO (`appendResearchLog`) et une ligne au journal : `OpenSEO : <analyses>, <crédits dépensés>, solde <crédits restants>`.
- Au premier passage où OpenSEO répond, remplis le contexte du projet msd-media.com (`openseo-seo-project-setup`, outils gratuits `get_project_context` et `update_project_context`) à partir de `STRATEGY.md`, `KPIS.md` et des pages cibles, **sans poser de questions** : personne ne répond pendant le passage. Le projet existe (msd-media.com) mais son marché par défaut est les États-Unis en anglais : passe toujours explicitement la France (location code 2250) et le français (`fr`) à chaque appel de recherche.
