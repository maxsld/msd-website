# Vérité commerciale

Relevé automatique de `scripts/check-verite.py`, à comparer au registre `seo-pilot/FAITS.md`. 9 écart(s) bloquant(s). Un écart bloquant dans une page que l'agence a le droit de modifier se corrige dans la source (JSON, Markdown) ; dans l'accueil, `llms.txt`, les CGV ou un prix, il remonte à Maxens dans « À toi ».

## Bloquant

### Prix MSD Media hors de /tarifs/ (9)
- `/` : « Dès 1 990 €, livrés en 21 jours. »
- `/` : « Dès 1 990 €. »
- `/en/` : « From €1,990, delivered in 21 days. »
- `/en/` : « From €1,990. »
- `/reserver-un-appel/` : « Les offres démarrent à 1 990 € et sont détaillées sur la page Tarifs." »
- `/reserver-un-appel/` : « Les offres démarrent à 1 990 € et sont détaillées sur la page Tarifs . »
- `/en/book-a-call/` : « Packages start at €1,990 and are detailed on the Pricing page." »
- `/en/book-a-call/` : « Packages start at €1,990 and are detailed on the Pricing page. »
- `llms.txt` : « - [Tarifs](https://msd-media.com/tarifs/) : Landing page à partir de 1 990 € (21 jours), Landing Express 2 990 € (7 jours, une place par mois), 1er mois de MSD Care Esse… »

## À relire (preuve à vérifier dans FAITS.md)

### Garantie (32)
- `/en/` : « No agency can guarantee a citation, but these foundations clearly improve your chances." »
- `/en/` : « No agency can guarantee a citation, but these foundations clearly improve your chances. »
- `/tarifs/` : « Une position garantie sur Google ou une citation par les IA : aucune agence ne peut la promettre »
- `/tarifs/msd-care/` : « Aucune garantie de position : nous montrons les chiffres, mois après mois »
- `/tarifs/msd-care/` : « Résultat garanti dès la première séance »
- `/terms/cgv.html` : « Article 6 — Responsabilité et garantie »
- `/site-web-dermatologue/` : « Une peau parfaite garantie »
- `/outils/generateur-llms-txt/` : « Un plus, pas une garantie »
- `/en/pricing/` : « A guaranteed Google ranking or AI citation: no agency can promise that »
- `/en/pricing/msd-care/` : « No ranking guarantee: we show you the numbers, month after month »
- `/en/pricing/msd-care/` : « Guaranteed results from the first session »
- `/en/landing-page-design/` : « name": "Does SEO guarantee visitors or customers? »
- … et 20 autre(s)

### Nombre de clients (3)
- `/a-propos/` : « Son parcours a été relayé dans Le Dauphiné Libéré et par Polytech Annecy-Chambéry , après plus de 30 clients accompagnés. »
- `/faq-seo/` : « +30 clients accompagnés en France, Suisse et Belgique. »
- `llms.txt` : « - +30 clients accompagnés »

### Systématiquement (7)
- `/a-propos/` : « Pas de chef de projet intermédiaire ni de ticket qui traîne : les clients citent systématiquement la fluidité des échanges et le respect des délais annoncés. »
- `/terms/cgv.html` : « Elles sont systématiquement adressées ou remises à chaque client préalablement à la conclusion du contrat, avec le devis correspondant. »
- `/plan-du-site/` : « 10 Erreurs à Éviter en Créant Son Site à Annecy Les dix erreurs qui reviennent systématiquement dans les projets de site web, ce qu'elles coûtent vraiment et comment les… »
- `/blog/articles/maillage-interne-guide-seo/` : « text":"Pas systématiquement. »
- `/blog/articles/maillage-interne-guide-seo/` : « Pas systématiquement. »
- `/blog/articles/google-business-profile-annecy-2026/` : « Ne pas y figurer revient à être invisible pour une grande partie de la clientèle potentielle, surtout à Annecy où 2M+ de visiteurs par an cherchent systématiquement en l… »
- `blog/sources/maillage-interne-guide-seo.md` : « Pas systématiquement. »

### Note sur 5 attribuée à MSD Media (7)
- `/creation-landing-page/` : « Chaque avis Trustpilot est noté 5 / 5."}}, {"@type": "Question »
- `/creation-landing-page/` : « Chaque avis Trustpilot est noté 5 / 5. »
- `/en/landing-page-design/` : « Each Trustpilot review is rated 5 / 5." »
- `/en/landing-page-design/` : « Each Trustpilot review is rated 5 / 5. »
- `/blog/articles/agence-landing-page-site-web-france-msd-media/` : « Chaque avis Trustpilot est noté 5 / 5. »
- `blog/sources/agence-landing-page-site-web-france-msd-media.md` : « Chaque avis Trustpilot est noté 5 / 5. »
- `data/services.json` : « Chaque avis Trustpilot est noté 5 / 5.</p>" »

### Numéro 1 (4)
- `/blog/articles/google-business-profile-annecy-2026/` : « Les avis Google : votre facteur de classement n°1 »
- `/blog/articles/seo-local-alsace-2026/` : « Pilier 1 : Google Business Profile — votre priorité n°1 »
- `/blog/articles/seo-local-alsace-2026/` : « Pilier 3 : Les avis clients — le signal de confiance n°1 »
- `/blog/articles/maintenance-site-web-annecy/` : « Et pourtant, c'est souvent la cause n°1 de perte de clients en ligne. »

## Tirets cadratins dans le texte visible

199 tirets dans 44 fichiers. On les retire quand on retouche une page pour une autre raison (deux phrases, ou deux-points), jamais en passe globale. Les plus touchés :

- `/terms/cgv.html` : 29
- `/tarifs/` : 12
- `/terms/politique-confidentialite.html` : 12
- `/realisations/merz-radiesse/` : 11
- `/terms/mentions.html` : 9
- `/blog/articles/google-business-profile-annecy-2026/` : 9
- `/landing-page-strasbourg/` : 8
- `/site-web-architecte/` : 8
- `/site-web-medecine-esthetique/` : 8
- `/site-web-artisan/` : 7
- `/site-web-restaurant/` : 7
- `/site-web-immobilier/` : 6
- `/site-web-avocat/` : 5
- `/site-web-medecin/` : 5
- `/blog/articles/agence-landing-page-site-web-france-msd-media/` : 5
