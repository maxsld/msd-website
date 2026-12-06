# Vérification mensuelle du panel de visiteurs simulés

Une entrée par mois, la plus récente en tête (`seo-pilot/PANEL.md`, « Vérification mensuelle du panel »). Compare ce que le panel prévoyait aux vrais chiffres (GA4, Clarity, Cal.com). Statuts : `fiable`, `à surveiller`, `non fiable`.

## 2026-12

Premier contrôle, fait le 2026-12-06. Historiques comparés : `panel-2026-11-23.json`, `panel-2026-11-29.json`, `panel-2026-12-06.json` (3 semaines, le panel existe depuis le 2026-11-24). Vrais chiffres : `latest.md` du 2026-12-06 (GA4, 28 jours) et relevés Clarity du 2026-11-09 au 2026-12-06.

**Statut : `fiable`** (2 accords sur 3 comparaisons possibles). À lire avec prudence : chaque comparaison repose sur 1 à 3 profils par semaine et sur 10 à 30 vraies sessions.

### Pages comparées

| Page | Ce que prévoyait le panel | Ce que montre la réalité | Verdict |
|---|---|---|---|
| /blog/articles/avis-google-medecin-que-repondre/ | 5 passages sur 3 semaines (S2 trois fois, R3 deux fois) : tous restent au premier écran, lisent la procédure, et partent sans cliquer vers la réservation (« j'ai eu ma réponse, je n'ai pas besoin d'un site »). | GA4 : 11 visites Google, 0 intention, 0 lead. Clarity : 5 sessions sur les relevés de novembre, défilement moyen 18 à 24 %, 0 retour rapide. | Accord : le panel voit les visiteurs repartir sans agir, la réalité aussi. Nuance : le panel les fait lire plus loin que le défilement réel. |
| / | 9 passages (L6, L9, T1 chaque semaine) : L6 réserve les 3 fois, L9 garde, T1 (témoin) part. Aucun départ au premier écran chez les cibles. | GA4 : 10 visites Google (requêtes de marque), 2 intentions, 0 lead. Clarity : 18 sessions réelles sur les relevés de novembre, défilement moyen 42 à 55 %, 0 retour rapide. | Accord : le panel voit des réservations sur l'accueil, GA4 y compte les seules intentions du site. |
| /en/ | 3 passages (S4 chaque semaine) : reste au premier écran, lit, visite 2 autres pages, garde. | Clarity : 30 sessions sur les relevés de novembre, dont 24 les 22/11 et 29/11 avec un défilement moyen de 7 à 9 % ; source « direct ou inconnu » pour l'essentiel. GA4 : aucune entrée Google comptée. | Désaccord : le panel voit un visiteur qui lit, Clarity des visiteurs qui ne défilent presque pas. Réserve : 1 seul profil joue cette page, et les sessions réelles sont peut-être en partie automatiques. |

Pages non comparables (moins de 10 visites GA4 et moins de 20 sessions Clarity) : toutes les autres, dont /tarifs/, les pages métier, les articles de prix et le comparatif. Ce sont pourtant les pages où le panel place la plupart de ses objections : elles ne sont donc pas vérifiées.

### Canaux

- Panel (profils cibles, 3 semaines) : le bouche-à-oreille et LinkedIn font le plus avancer vers la réservation, puis les IA, Google en dernier.
- Réalité : GA4 sur 28 jours compte 23 visites Google (2 intentions, 0 lead), 1 visite LinkedIn (0 intention), 0 visite venue d'une IA, 32 en direct (0 intention) et 1 lead venu d'un annuaire (designrush.com). Cal.com : 0 rendez-vous en octobre et en novembre, source non renseignée (`ventes-pilot/journal.md`).
- Pas assez de données : LinkedIn et les IA ont 0 ou 1 vraie visite, aucun rendez-vous n'a de source déclarée. La ligne ne compte pas dans le verdict.

### À savoir pour le prochain contrôle

- Le relevé Clarity du 2026-12-06 contient 10 sessions sur 11 venues de `127.0.0.1` (site ouvert en local, 295 s de temps actif), comme celui du 2026-11-03 (37 sessions locales). Elles ont été écartées des comparaisons ci-dessus. Dans `clarity.md`, la ligne « / : 10 sessions, défilement 5 % » de cette semaine ne décrit donc pas de vrais visiteurs.
- Prochain contrôle : dimanche 2027-01-03.
