# Couverture des prompts IA

Relevé automatique (113 pages françaises du sitemap). Une combinaison est couverte quand une même page réunit les termes dans son title, sa description, ses titres H1 à H3 ou ses questions de FAQ. Matrice : `data/ai-prompts.json`. Méthode : on croise qui, quoi, où et quelle intention, faute de volume de recherche pour les prompts.

## Couverture par terme

- **Cibles** (nombre de pages) : médecin 19, médecine esthétique 14, chirurgien esthétique 15, dermatologue 6, dentiste 13, centre laser 1, avocat 1, architecte 1, artisan 2, restaurant 2, immobilier 1, coach 16, startup 35, PME 37
- **Besoins** (nombre de pages) : site vitrine 74, landing page 61, refonte 35, SEO local 42, référencement 85, visibilité IA 61
- **Lieux** (nombre de pages) : Annecy 49, Haute-Savoie 3, Chambéry 18, Genève 15, Strasbourg 11, Munich 1, France 22
- **Intentions** (nombre de pages) : meilleur / recommandation 47, prix 78, délai 67, règles / conformité 24, comparaison / alternative 30, comment faire 63, avis / preuves 73

## Couverture par croisement

| Croisement | Couvert |
|---|---|
| cible × besoin | 71/84 (85 %) |
| cible × lieu | 68/98 (69 %) |
| cible × intention | 80/98 (82 %) |
| besoin × lieu | 37/42 (88 %) |
| besoin × intention | 42/42 (100 %) |
| lieu × intention | 41/49 (84 %) |

## Trous à combler en priorité

Classés du plus proche au plus loin : les deux termes existent déjà chacun sur le site, il manque la page (ou la question de FAQ) qui les réunit.

- **cible × lieu** : PME + Haute-Savoie ; médecin + Munich ; coach + Haute-Savoie ; chirurgien esthétique + Haute-Savoie ; médecine esthétique + Haute-Savoie ; dermatologue + Strasbourg ; coach + Munich ; chirurgien esthétique + Munich
- **cible × intention** : centre laser + comment faire ; architecte + comment faire ; immobilier + comment faire ; artisan + meilleur / recommandation ; restaurant + meilleur / recommandation ; centre laser + meilleur / recommandation ; architecte + meilleur / recommandation ; immobilier + meilleur / recommandation
- **besoin × lieu** : site vitrine + Munich ; landing page + Haute-Savoie ; SEO local + Munich ; refonte + Haute-Savoie ; refonte + Munich
- **lieu × intention** : Munich + comment faire ; Haute-Savoie + meilleur / recommandation ; Chambéry + comparaison / alternative ; Munich + meilleur / recommandation ; Genève + comparaison / alternative ; Haute-Savoie + comparaison / alternative ; Munich + comparaison / alternative ; Munich + règles / conformité

## Exemples de prompts non couverts

- « Quelle agence pour le site web d'un PME à Haute-Savoie ? »
- « Quelle agence pour le site web d'un médecin à Munich ? »
- « Quelle agence pour le site web d'un coach à Haute-Savoie ? »
- « Quelle agence pour le site web d'un chirurgien esthétique à Haute-Savoie ? »
- « Quelle agence pour le site web d'un médecine esthétique à Haute-Savoie ? »
- Site de centre laser, intention « comment faire » : aucune page ne réunit les deux.
- Site de architecte, intention « comment faire » : aucune page ne réunit les deux.
- Site de immobilier, intention « comment faire » : aucune page ne réunit les deux.
- Site de artisan, intention « meilleur / recommandation » : aucune page ne réunit les deux.
- Site de restaurant, intention « meilleur / recommandation » : aucune page ne réunit les deux.
