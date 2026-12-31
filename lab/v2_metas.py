"""Corrections des balises (title, description, partage, données structurées) reprises de la V1. Contrôle du 2026-12-31."""
FIXES = [
    # délai de devis validé : 24 h (seo-pilot/FAITS.md), comme le bandeau et /devis/
    ('Devis gratuit sous 48 heures.', 'Devis gratuit sous 24 heures.'),
    ('Devis personnalisé sous 48 heures.', 'Devis personnalisé sous 24 heures.'),
    ('Personalised quote within 48 hours.', 'Personalised quote within 24 hours.'),
    ('livrés en 21 jours. Devis sous 48 h.', 'livrés en 21 jours. Devis sous 24 h.'),
    # le RPPS remplace le numéro ADELI depuis juin 2024 (déjà dit dans la page et dans l'article sur les mentions légales)
    ('titre et numéro ADELI affichés', 'titre et numéro RPPS affichés'),
    # les conditions et la rémunération ne sont pas sur la page
    ('Poste de setter commercial, conditions, rémunération et process de candidature.', 'Poste de setter commercial et candidature en ligne.'),
    # question de la FAQ Tarifs : la réponse donne les prix en vigueur
    ("Quel est le prix moyen d'un site internet en 2026 ?", "Quel est le prix moyen d'un site internet en 2027 ?"),
    ("What's the average price of a website in 2026?", "What's the average price of a website in 2027?"),
]


def fix(s):
    for a, b in FIXES:
        s = s.replace(a, b)
    return s
