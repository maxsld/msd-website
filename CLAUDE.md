<!-- docs-workflow:start -->
## Documentation du projet (`docs/`)

Ce projet tient sa documentation dans `docs/`. À respecter dans chaque session :

1. **Au début** : lire `docs/INDEX.md`, puis la passation la plus récente de `docs/handoff/` (nom en `AAAA-MM-JJ-…`).
2. **Pendant** : chaque changement notable (fonctionnalité, correction, refonte, configuration, déploiement) ajoute une ligne datée en haut de `docs/CHANGELOG.md`, rubrique du jour.
3. **Décision d'architecture** (stack, base de données, hébergement, structure des dossiers, librairie importante, schéma de données, sécurité) : créer `docs/adr/NNNN-titre-court.md` à partir de `docs/adr/0000-modele.md`, et l'ajouter à la liste de `docs/adr/README.md`.
4. **Fin de session, ou quand le contexte approche de sa limite** : écrire `docs/handoff/AAAA-MM-JJ-sujet.md` à partir de `docs/handoff/0000-modele.md` (fait, en cours, prochaines étapes, pièges, fichiers touchés, commandes utiles). La session suivante doit pouvoir reprendre sans rien relire d'autre.
5. **Structure** : un nouveau dossier ou document est ajouté à `docs/INDEX.md`. Ne rien inventer dans ces fichiers : uniquement ce qui est vérifiable dans le code, dans git ou dans la conversation.

**Propre à ce dépôt :** les changements SEO (titres, contenus, articles) se journalisent dans `seo-pilot/journal.md`, pas dans `docs/CHANGELOG.md`, qui sert aux changements techniques (code, design, scripts, configuration). Les routines automatiques (agence SEO, ventes, contenu) suivent leurs propres consignes (`seo-pilot/PROMPT.md` et équivalents) et n'écrivent pas de passation. `docs/` et `CLAUDE.md` sont exclus de la mise en ligne (`.vercelignore`).
<!-- docs-workflow:end -->
