"""Avant la mise en ligne seulement : depuis le 2026-12-31 au soir, les prix sont de nouveau affichés sur les pages du site.

Décision de Maxens du 2026-12-31 : les prix MSD Media ne s'affichent que sur /tarifs/ et /en/pricing/,
et MSD Care est retiré de la V2.

- accueil (lab/home-v2/index.html) et pages qui en reprennent la section tarifs : cartes sans prix, lien vers les tarifs ;
- with_prices() remet les prix dans cette même section pour /tarifs/ et /en/pricing/ ;
- no_care() retire MSD Care des textes repris de la V1 (tarifs FR et EN, données structurées comprises) ;
- no_price() retire les prix des balises de l'accueil anglais, reprises de la V1.
"""
import re

PRICES = {'landing': ('dès', '1 990 €', 'from', '€1,990'), 'vitrine': ('dès', '3 990 €', 'from', '€3,990')}


def with_prices(sec):
    en = 'data-prix="landing">See pricing' in sec
    for k, (fa, fp, ea, ep) in PRICES.items():
        a, p = (ea, ep) if en else (fa, fp)
        sec, n = re.subn(rf'<p class="plan__see t14"><a [^>]*data-prix="{k}">.*?</a></p>',
                         f'<p class="plan__price h1"><small>{a}</small>{p}</p>', sec, flags=re.S)
        assert n == 1, k
    x, y = (('with your project ahead of the others.', ' €2,990.') if en else ('votre projet passe avant les autres.', ' 2 990 €.'))
    assert sec.count(x) == 1
    sec = sec.replace(x, x + y)
    note = ('Net prices: VAT not applicable (article 293 B of the French tax code). 50% deposit on signing, balance at delivery.' if en
            else 'Prix nets : TVA non applicable (article 293 B du CGI). Acompte de 50 % à la signature, solde à la livraison.')
    i = sec.rindex('</div>')
    return sec[:i].rstrip() + f'\n      <p class="legal-note t13">{note}</p>\n    ' + sec[i:]


CARE = [
    (r',\s*\{\s*"@type": "Offer",\s*"name": "MSD Care",.*?msd-care/"\s*\}', ''),
    (r', premier mois de MSD Care Essentiel inclus', ''),
    (r', first month of MSD Care Essential included', ''),
    (r"\s*Si vous préférez ne rien gérer, MSD Care .*?par mois\.", ''),
    (r"\s*If you'd rather not manage anything, MSD Care .*?per month\.", ''),
    (r'\s*: la maintenance MSD Care est en option', ''),
    (r': MSD Care maintenance is optional', ''),
    (r' : elle passe par MSD Care, dont le premier mois est inclus avec une landing page', ''),
    (r': that is what MSD Care is for, and its first month is included with a landing page', ''),
    (r'\s*<li>(?:(?!</li>).)*MSD Care(?:(?!</li>).)*</li>', ''),
]


def no_care(s):
    for a, b in CARE:
        s = re.sub(a, b, s, flags=re.S)
    return s


def no_price(s):
    s = s.replace('From €1,990, delivered in 21 days.', 'Delivered in 21 days.')
    return s.replace('A landing page starts at €1,990 and a showcase website at €3,990. The final price depends on',
                     'The price depends on').replace('A 30-minute call is enough', 'All plans and prices are on the Pricing page. A 30-minute call is enough')
