# Couverture des prompts IA

Relevé automatique (115 pages françaises du sitemap). Une combinaison est couverte quand une même page réunit les termes dans son title, sa description, ses titres H1 à H3 ou ses questions de FAQ. Matrice : `data/ai-prompts.json`. Méthode : on croise qui, quoi, où et quelle intention, faute de volume de recherche pour les prompts.

## Couverture par terme

- **Cibles** (nombre de pages) : médecin 21, médecine esthétique 13, chirurgien esthétique 12, dermatologue 6, dentiste 10, centre laser 1, avocat 1, architecte 1, artisan 3, restaurant 3, immobilier 1, coach 16, startup 35, PME 39
- **Besoins** (nombre de pages) : site vitrine 74, landing page 65, refonte 35, SEO local 42, référencement 77, visibilité IA 61
- **Lieux** (nombre de pages) : Annecy 48, Haute-Savoie 5, Chambéry 19, Genève 15, Strasbourg 11, Munich 1, France 27
- **Intentions** (nombre de pages) : meilleur / recommandation 55, prix 78, délai 70, règles / conformité 33, comparaison / alternative 30, comment faire 68, avis / preuves 62

## Couverture par croisement

| Croisement | Couvert |
|---|---|
| cible × besoin | 70/84 (83 %) |
| cible × lieu | 71/98 (72 %) |
| cible × intention | 81/98 (83 %) |
| besoin × lieu | 39/42 (93 %) |
| besoin × intention | 42/42 (100 %) |
| lieu × intention | 42/49 (86 %) |

## Trous à combler en priorité

Classés du plus proche au plus loin : les deux termes existent déjà chacun sur le site, il manque la page (ou la question de FAQ) qui les réunit.

- **cible × lieu** : médecin + Munich ; coach + Haute-Savoie ; médecine esthétique + Haute-Savoie ; chirurgien esthétique + Haute-Savoie ; dermatologue + Strasbourg ; coach + Munich ; dentiste + Haute-Savoie ; médecine esthétique + Munich
- **cible × intention** : centre laser + comment faire ; architecte + comment faire ; immobilier + comment faire ; avocat + avis / preuves ; architecte + avis / preuves ; immobilier + avis / preuves ; centre laser + meilleur / recommandation ; architecte + meilleur / recommandation
- **besoin × lieu** : site vitrine + Munich ; SEO local + Munich ; refonte + Munich
- **lieu × intention** : Munich + comment faire ; Munich + meilleur / recommandation ; Chambéry + comparaison / alternative ; Genève + comparaison / alternative ; Haute-Savoie + comparaison / alternative ; Munich + règles / conformité ; Munich + comparaison / alternative

## Exemples de prompts non couverts

- « Quelle agence pour le site web d'un médecin à Munich ? »
- « Quelle agence pour le site web d'un coach à Haute-Savoie ? »
- « Quelle agence pour le site web d'un médecine esthétique à Haute-Savoie ? »
- « Quelle agence pour le site web d'un chirurgien esthétique à Haute-Savoie ? »
- « Quelle agence pour le site web d'un dermatologue à Strasbourg ? »
- Site de centre laser, intention « comment faire » : aucune page ne réunit les deux.
- Site de architecte, intention « comment faire » : aucune page ne réunit les deux.
- Site de immobilier, intention « comment faire » : aucune page ne réunit les deux.
- Site de avocat, intention « avis / preuves » : aucune page ne réunit les deux.
- Site de architecte, intention « avis / preuves » : aucune page ne réunit les deux.
