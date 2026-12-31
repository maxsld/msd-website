"""Pages pratiques au modèle V2 : réservation d'appel, contact, confirmations, plan du site, 404.

Le contenu vient de la page en ligne (titre, textes, FAQ, formulaire, réservation) ; seuls la mise en page
et les styles changent. Le widget de réservation garde son balisage (assets/js/booking-picker.js le pilote)
et le formulaire de contact garde ses champs, son action Formspree et Turnstile.
Les pages anglaises (en/contact, en/book-a-call) passent par les mêmes fonctions avec lang='en'.
"""
import json
import os
import re

from v2_film import film_section
from v2_sectors import ROOT, esc

L = {
    'fr': {
        'book_kicker': 'Réserver un appel', 'book_count': ('30 min', 'en visio, gratuit et sans engagement'),
        'book_get': 'Ce que vous obtenez', 'write': 'Vous préférez écrire ?', 'faq': 'Questions fréquentes',
        'contact_kicker': 'Contact', 'contact_count': ('24 h', 'pour une réponse claire'),
        'other_ways': 'Autres façons de nous joindre', 'call': 'Réserver un appel', 'call_d': '30 minutes en visio avec Maxens',
        'quote': 'Demander un devis', 'quote_d': 'Quelques questions, devis sous 24 h',
        'wa_d': 'Réponse rapide, en semaine', 'mail_d': 'Pour envoyer un document ou un brief',
        'home': "Retour à l'accueil",
        'book_href': '/reserver-un-appel/', 'quote_href': '/devis/', 'home_href': '/',
    },
    'en': {
        'book_kicker': 'Book a call', 'book_count': ('30 min', 'video call, free, no commitment'),
        'book_get': 'What you get', 'write': 'Prefer to write?', 'faq': 'Frequently asked questions',
        'contact_kicker': 'Contact', 'contact_count': ('24 h', 'for a clear answer'),
        'other_ways': 'Other ways to reach us', 'call': 'Book a call', 'call_d': '30-minute video call with Maxens',
        'quote': None, 'quote_d': None,
        'wa_d': 'Quick reply on weekdays', 'mail_d': 'To send a document or a brief',
        'home': 'Back to home',
        'book_href': '/en/book-a-call/', 'quote_href': None, 'home_href': '/en/',
    },
}
WA = 'https://wa.me/33783141287'
MAIL = 'maxens.soldan@msd-media.com'
ARROW = '<span class="square-btn" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>'


def live(slug):
    return open(os.path.join(ROOT, slug, 'index.html'), encoding='utf-8').read()


def text(s):
    import html as H
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def first(pat, s, default=''):
    m = re.search(pat, s, re.S)
    return m.group(1) if m else default


def section_of(page, cls):
    i = page.index(f'<section class="{cls}')
    j = page.index('</section>', i)
    return page[i:j]


def faq_items(page):
    try:
        f = section_of(page, 'faq')
    except ValueError:
        return []
    out = []
    for q, a in re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', f, re.S):
        a = re.sub(r'\s(data-i18n|class)="[^"]*"', '', a).strip()
        out.append((text(q), a if a.startswith('<') else f'<p>{a}</p>'))
    return out


def faq_block(items, title):
    if not items:
        return ''
    det = '\n        '.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary>{a}</details>'
                             for i, (q, a) in enumerate(items))
    return f'''<section class="sec" id="faq">
    <div class="wrap">
      <h2 class="h2 faqk__title">{title}</h2>
      <div class="faqk">
        {det}
      </div>
    </div>
  </section>'''


def bhero(kicker, h1, lead, count=None, extra=''):
    c = f'<div class="bhero__count"><b>{esc(count[0])}</b>{esc(count[1])}</div>' if count else ''
    ld = f'<p class="bhero__lead">{lead}</p>' if lead else ''
    return f"""<section class="bhero">
    <div class="wrap">
      <div class="bhero__top">
        <div><div class="bhero__kicker">{esc(kicker)}</div><h1 class="h1">{h1}</h1>{ld}</div>
        {c}
      </div>{extra}
    </div>
  </section>"""


def mail_link(label):
    return f'<a href="mailto:{MAIL}">{label}</a>'


# ------------------------------------------------------------------ réservation d'appel
def p_booking(sh, src='reserver-un-appel', lang='fr'):
    t = L[lang]
    page = live(src)
    hero_ = section_of(page, 'booking-hero')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', hero_))
    sub = text(first(r'<p class="booking-hero__sub">(.*?)</p>', hero_))
    # carte de réservation : balisage d'origine (piloté par booking-picker.js), sans commentaires
    a = hero_.index('<div class="booking-card"')
    b = hero_.index('<div class="booking-hero__rest">')
    card = re.sub(r'<!--.*?-->', '', hero_[a:b], flags=re.S).strip()
    card = card[:card.rindex('</div>') + len('</div>')]
    items = [text(x) for x in re.findall(r'<li>(?:<svg.*?</svg>)?(.*?)</li>',
                                         first(r'<ul class="booking-hero__list">(.*?)</ul>', hero_), re.S)]
    person = re.search(r'<img src="([^"]+)" alt="([^"]*)"', first(r'booking-hero__avatar">(.*?)</span>', hero_))
    who = first(r'<p><strong>(.*?)</strong>(.*?)</p>', first(r'booking-hero__person">(.*?)</div>', hero_))
    role = text(re.search(r'<p><strong>.*?</strong>(.*?)</p>', first(r'booking-hero__person">(.*?)</div>', hero_), re.S).group(1))
    lis = ''.join(f'<li>{esc(x)}</li>' for x in items)
    img = ('/' + re.sub(r'^(?:\.\./|/)+', '', person.group(1))) if person else ''
    aside = f"""<aside class="bk__aside">
        <div class="bk__title">{t['book_get']}</div>
        <ul class="bk__list">{lis}</ul>
        <div class="bk__person"><img src="{esc(img)}" alt="{esc(person.group(2) if person else '')}" width="1080" height="607" loading="lazy"><p><b>{esc(text(who))}</b>{esc(role)}</p></div>
        <p class="bk__alt">{t['write']} <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a> · {mail_link('E-mail')}</p>
      </aside>"""
    sec = f"""<section class="sec" id="creneau-v2" style="padding-top: 8px">
    <div class="wrap bk">
      {card}
      {aside}
    </div>
  </section>"""
    return [bhero(t['book_kicker'], esc(h1), esc(sub), t['book_count']), sec, sh.sec(sid='avis'),
            faq_block(faq_items(page), t['faq']),
            '<script src="/assets/js/booking-picker.min.js" defer></script>']


# ------------------------------------------------------------------ contact
def p_contact(sh, src='contact', lang='fr'):
    t = L[lang]
    page = live(src)
    h = section_of(page, 'hero')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', h))
    lead = text(first(r'<p class="hero__subheading">(.*?)</p>', h))
    form = first(r'(<form class="contact-form".*?</form>)', page)
    form = re.sub(r'<!--.*?-->', '', form, flags=re.S)
    ways = [(t['book_href'], t['call'], t['call_d'])]
    if t['quote']:
        ways.append((t['quote_href'], t['quote'], t['quote_d']))
    ways += [(WA, 'WhatsApp', t['wa_d']), (f'mailto:{MAIL}', MAIL, t['mail_d'])]
    blank = ' target="_blank" rel="noopener"'
    lst = ''.join(
        f'<a class="cway" href="{esc(u)}"{blank if u.startswith("https://wa") else ""}>'
        f'<span><b>{esc(n)}</b>{esc(d)}</span>{ARROW}</a>' for u, n, d in ways)
    sec = f"""<section class="sec" id="formulaire" style="padding-top: 8px">
    <div class="wrap qwrap">
      <div class="qform cform">{form}</div>
      <aside class="qaside">
        <div class="qaside__title">{t['other_ways']}</div>
        <div class="cways">{lst}</div>
      </aside>
    </div>
  </section>"""
    return [bhero(t['contact_kicker'], esc(h1), esc(lead), t['contact_count']), sec,
            '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>']


# ------------------------------------------------------------------ confirmations
def p_confirm_booking(sh):
    page = live('confirmation-reservation-appel')
    m = page[page.index('<main'):]
    kicker = text(first(r'<p class="section-tag[^"]*">(.*?)</p>', m)) or 'Réservation confirmée'
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    h1 = re.sub(r'\s+', ' ', h1).strip()
    if not h1.endswith('.'):
        h1 += '.'
    edit = re.search(r'<a[^>]*href="([^"]+)"[^>]*>\s*Modifier mon créneau', m)
    btns = (f'<div class="ubtns">'
            + (f'<a class="btn btn--dark btn--sm" href="{esc(edit.group(1))}">Modifier mon créneau</a>' if edit else '')
            + f'<a class="btn btn--outline btn--sm" href="/">{L["fr"]["home"]}</a></div>')
    lead = 'La confirmation et le lien de la visio vous arrivent par e-mail.'
    return [bhero(kicker, esc(h1), lead, None, btns), film_section(), sh.sec(sid='avis')]


def p_confirm_contact(sh):
    page = live('confirmation-contact')
    m = page[page.index('<main'):]
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    paras = [text(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', m[m.index('</h1>'):m.index('<footer') if '<footer' in m else None], re.S)]
    lead = next((p for p in paras if 'vive voix' in p), '')
    btns = ('<div class="ubtns"><a class="btn btn--dark btn--sm" href="/reserver-un-appel/">Réserver un appel</a>'
            f'<a class="btn btn--outline btn--sm" href="/">{L["fr"]["home"]}</a></div>')
    return [bhero('Confirmation', esc(h1), esc(lead), ('30+', 'clients accompagnés en France, Suisse et Belgique'), btns),
            sh.sec(sid='realisations')]


# ------------------------------------------------------------------ plan du site
def p_plan(sh):
    page = live('plan-du-site')
    m = page[page.index('<main'):page.index('</main>')]
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    groups = []
    for title, body in re.findall(r'<h2[^>]*>(.*?)</h2>\s*<ul>(.*?)</ul>', m, re.S):
        name = text(re.sub(r'<small>.*?</small>', '', title))
        links = [(u, text(a)) for u, a in re.findall(r'<li><a href="([^"]+)">(.*?)</a>', body, re.S)]
        groups.append([name, links])
    # pages qui n'existent que dans la V2, et pages retirées
    generic = json.load(open(os.path.join(ROOT, 'lab', 'v2-services-generiques.json'), encoding='utf-8'))
    import v2_devis
    extra = [(f'https://msd-media.com/{k}/', v.get('title', k).split(' | ')[0]) for k, v in generic.items()]
    extra.append(('https://msd-media.com/devis/', v2_devis.TITLE.split(' | ')[0]))
    for g in groups:
        g[1] = [(u, a) for u, a in g[1] if '/msd-care/' not in u]
        if g[0].startswith('Offres'):
            g[1] = extra + g[1]
    total = sum(len(g[1]) for g in groups)
    body = ''.join(
        f'<div class="pgroup"><h2 class="pgroup__l">{esc(n)}<span>{len(ls)}</span></h2><ul class="pgroup__list">'
        + ''.join(f'<li><a href="{esc(u)}">{esc(a)}</a></li>' for u, a in ls) + '</ul></div>' for n, ls in groups)
    lead = 'Toutes les pages de msd-media.com, classées par thème.'
    return [bhero('Plan du site', esc(h1), lead, (str(total), 'pages, de l\'accueil au blog')),
            f'<section class="sec" style="padding-top: 16px"><div class="wrap">{body}</div></section>']


# ------------------------------------------------------------------ 404
def p_404(sh):
    btns = ('<div class="ubtns"><a class="btn btn--dark btn--sm" href="/">Retour à l\'accueil</a>'
            '<a class="btn btn--outline btn--sm" href="/realisations/">Voir nos réalisations</a>'
            '<a class="btn btn--outline btn--sm" href="/reserver-un-appel/">Réserver un appel</a></div>'
            '<p class="u404__redir">Vous allez être redirigé vers l\'accueil dans <b data-count>10</b> secondes.</p>')
    js = """<script>
(function () {
  var n = 10, el = document.querySelector('[data-count]');
  var t = setInterval(function () { n--; if (el) el.textContent = n; if (n <= 0) { clearInterval(t); location.href = '/'; } }, 1000);
})();
</script>"""
    return [bhero('Erreur 404', 'Page introuvable.', 'La page demandée n\'existe pas ou a changé d\'adresse.', None, btns), js]


# ------------------------------------------------------------------ affiliation (FR) / referral program (EN)
def p_affiliation(sh, src='affiliation', lang='fr'):
    page = live(src)
    m = page[page.index('<main'):page.index('</main>')]
    h = section_of(m, 'hero')
    kicker = text(first(r'<p class="section-tag[^"]*">(.*?)</p>', h))
    h1 = first(r'<h1[^>]*>(.*?)</h1>', h)
    h1 = re.sub(r'<span class="affiliate-green">(.*?)</span>', r'\1', h1)
    h1 = re.sub(r'</?span[^>]*>', '', h1).strip()
    lead = text(first(r'<p class="hero__subheading">(.*?)</p>', h))
    acts = re.findall(r'<a class="hero__btn[^"]*" (href="[^"]*"[^>]*)>(.*?)</a>', first(r'<div class="hero__actions"[^>]*>(.*?)</div>', h))
    btns = '<div class="ubtns">' + ''.join(
        f'<a class="btn {"btn--dark" if i == 0 else "btn--outline"} btn--sm" {a}>{text(t)}</a>'
        for i, (a, t) in enumerate(acts) if '#comment' not in a and '#how' not in a) + '</div>'
    est = first(r'(<div class="affiliate-estimator".*?</div>\s*</div>\s*</div>)\s*(?:</section>|$)', h)
    # étapes
    pt = section_of(m, 'affiliate-partnership')
    st_title = text(first(r'<h3[^>]*>(.*?)</h3>', pt))
    st_lead = text(first(r'<p class="affiliate-partnership__lead">(.*?)</p>', pt))
    steps = re.findall(r'<article class="affiliate-partnership__step">\s*<span>(.*?)</span>\s*<div>\s*<h4>(.*?)</h4>\s*<p>(.*?)</p>', pt, re.S)
    cards = ''.join(f'<div class="scard"><span class="scard__num">{esc(n)}</span><h3 class="h3">{t}</h3><p class="t14 muted">{d}</p></div>'
                    for n, t, d in steps)
    steps_sec = f"""<section class="sec" id="{"comment-ca-marche" if lang == "fr" else "how-it-works"}">
    <div class="wrap">
      <div class="split-head split-head--stack"><h2 class="h2">{esc(st_title)}</h2><p class="t17 muted sec__intro">{esc(st_lead)}</p></div>
      <div class="scards scards--4">{cards}</div>
    </div>
  </section>"""
    # formulaire
    rc = section_of(m, 'affiliate-recommendation')
    f_title = text(first(r'<h3[^>]*>(.*?)</h3>', rc))
    f_lead = text(first(r'affiliate-recommendation__heading">.*?<p>(.*?)</p>', rc))
    form = first(r'(<form class="affiliate-form.*?</form>)', rc)
    form_sec = f"""<section class="sec" id="affiliate-recommendation">
    <div class="wrap qwrap">
      <div class="qform cform"><h2 class="h2 cform__title">{esc(f_title)}</h2><p class="t17 muted cform__lead">{esc(f_lead)}</p>{form}</div>
      <aside class="qaside">
        <div class="qaside__title">{esc(kicker)}</div>
        <ol class="qsteps">{''.join(f'<li><b>{t}</b><span>{d}</span></li>' for _, t, d in steps)}</ol>
      </aside>
    </div>
  </section>"""
    title = 'FAQ affiliation' if lang == 'fr' else 'Referral program FAQ'
    js = [x for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', page[page.index('<body'):], re.S) if 'affiliate' in x]
    return [bhero(kicker, h1, esc(lead), None, f'{btns}<div class="aest">{est}</div>'), steps_sec, form_sec,
            faq_block(faq_items(m), title), sh.sec(sid='avis'),
            '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>',
            ''.join(f'<script>{x}</script>' for x in js)]


# ------------------------------------------------------------------ outils gratuits
ARROW = '<span class="square-btn" aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>'
TOOLS = ['audit-site', 'chatgpt-peut-il-lire-mon-site', 'apercu-google', 'generateur-llms-txt']


def p_tool(sh, slug):
    """Page d'un outil gratuit : formulaire et moteur d'origine (assets/js/outils.min.js), habillage V2."""
    page = live('outils/' + slug)
    h = section_of(page, 'hero')
    kicker = text(first(r'<p class="section-tag[^"]*">(.*?)</p>', h))
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', h))
    lead = text(first(r'<p class="hero__subheading">(.*?)</p>', h))
    tool = section_of(page, 'tool-section')
    card = tool[tool.index('<div class="tool-card"'):]
    card = re.sub(r'\s*<!--.*?-->', '', card, flags=re.S).replace(' style="margin-top:0.5rem"', '').replace(' style="margin:0 0 0.5rem"', '')
    wide = 'tool-section--wide' in tool[:120]
    tool_sec = f"""<section class="sec tool-sec" id="outil">
    <div class="wrap">
      <div class="tool-wrap{' tool-wrap--wide' if wide else ''}">{card.rstrip()}</div>
    </div>
  </section>"""
    ft = section_of(page, 'tool-features')
    ft_title = text(first(r'<h2 class="tool-statement">(.*?)</h2>', ft))
    feats = re.findall(r'<div class="tool-feature">.*?<h3>(.*?)</h3>\s*<p>(.*?)</p>', ft, re.S)
    cards = ''.join(f'<div class="scard"><span class="scard__num">{i:02d}</span><h3 class="h3">{t}</h3><p class="t14 muted">{d}</p></div>'
                    for i, (t, d) in enumerate(feats, 1))
    feat_sec = f"""<section class="sec" id="outil-explications">
    <div class="wrap">
      <div class="split-head split-head--stack"><h2 class="h2">{esc(ft_title)}</h2></div>
      <div class="scards scards--{len(feats)}">{cards}</div>
    </div>
  </section>"""
    tt = section_of(page, 'tool-tiles')
    tiles = []
    for a in re.split(r'<article class="tool-tile', tt)[1:]:
        href = first(r'<a class="hero__btn[^"]*" href="([^"]+)"', a)
        tiles.append(f"""<a class="ttile" href="{esc(href)}">
          <span class="ttile__cat">Outil gratuit</span>
          <h2 class="ttile__title">{esc(text(first(r'<h2 class="tool-tile__title">(.*?)</h2>', a)))}</h2>
          <p>{esc(text(first(r'<p class="tool-tile__lead">(.*?)</p>', a)))}</p>
          <span class="ttile__foot"><span>{esc(text(first(r'<a class="hero__btn[^"]*"[^>]*>(.*?)</a>', a)))}</span>{ARROW}</span>
        </a>""")
    tiles_sec = f"""<section class="sec sec--white" id="outils-liste">
    <div class="wrap">
      <div class="split-head split-head--stack"><h2 class="h2">{esc(text(first(r'<h2 class="tool-statement">(.*?)</h2>', tt)))}</h2></div>
      <div class="tgrid tgrid--3">{''.join(tiles)}</div>
    </div>
  </section>"""
    return [bhero(kicker, h1, esc(lead)), tool_sec, feat_sec, tiles_sec, sh.sec(sid='avis'), sh.sec(sid='contact'),
            '<script src="/assets/js/outils.min.js" defer></script>']


PAGES = {
    'reserver-un-appel': p_booking, 'contact': p_contact,
    'confirmation-reservation-appel': p_confirm_booking, 'confirmation-contact': p_confirm_contact,
    'plan-du-site': p_plan, '404': p_404, 'affiliation': p_affiliation,
}
for _t in TOOLS:
    PAGES['outils/' + _t] = (lambda sh, _t=_t: p_tool(sh, _t))


CSS = r"""
/* ---- pages pratiques (lab/v2_util.py) ---- */
.ubtns { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 32px; }
.u404__redir { margin: 20px 0 0; font-size: 13px; line-height: 18px; color: var(--muted); }
/* réservation */
.bk { display: grid; grid-template-columns: minmax(0, 1fr) 320px; gap: 48px; align-items: start; }
.booking-card { background: var(--card); padding: 40px; min-width: 0; }
.booking-steps { list-style: none; display: flex; gap: 24px; margin: 0 0 32px; padding: 0 0 20px; border-bottom: 1px solid var(--divider); }
.booking-steps li { display: flex; align-items: center; gap: 10px; font-size: 14px; line-height: 20px; color: var(--muted); }
.booking-steps li b { display: grid; place-items: center; width: 28px; height: 28px; background: var(--bg); color: var(--muted); font-size: 13px; font-weight: 600; }
.booking-steps li.is-on { color: var(--fg); }
.booking-steps li.is-on b { background: var(--fg); color: #fff; }
.booking-steps li.is-done b { background: var(--fg); color: #fff; }
.booking-q, .booking-label { margin: 0 0 14px; font-size: 15px; line-height: 20px; font-weight: 600; display: flex; flex-wrap: wrap; align-items: baseline; gap: 8px 12px; }
.booking-label span { font-weight: 400; font-size: 13px; color: var(--muted); }
.booking-goals { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 28px; }
.booking-goal { padding: 11px 16px; border: 0; background: var(--bg); font: inherit; font-size: 14px; line-height: 18px; color: var(--fg); cursor: pointer; box-shadow: inset 0 0 0 1px transparent; transition: background .15s ease, box-shadow .15s ease; }
.booking-goal:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.booking-goal[aria-pressed="true"] { background: var(--fg); color: #fff; }
.booking-field { margin-bottom: 24px; }
.booking-field label { display: block; margin-bottom: 12px; font-size: 15px; line-height: 20px; font-weight: 600; }
.booking-field label span { font-weight: 400; color: var(--muted); }
.booking-field input { display: block; width: 100%; padding: 15px 16px; border: 0; border-radius: 0; background: var(--bg); font: inherit; font-size: 15px; color: var(--fg); outline: 0; box-shadow: inset 0 0 0 1px transparent; }
.booking-field input:focus { box-shadow: inset 0 0 0 1px var(--fg); background: var(--card); }
.booking-cta { display: flex; align-items: center; justify-content: center; width: 100%; padding: 18px 24px; border: 0; background: var(--fg); color: #fff; font: inherit; font-size: 15px; font-weight: 500; letter-spacing: -0.2px; cursor: pointer; text-decoration: none; }
.booking-cta:disabled { background: var(--bg); color: var(--muted); cursor: default; }
.booking-note { margin: 14px 0 0; font-size: 13px; line-height: 19px; color: var(--muted); }
.booking-note a, .booking-card__fallback a { color: var(--fg); text-decoration: underline; }
.booking-back { padding: 0; border: 0; background: none; font: inherit; font-size: 13px; font-weight: 400; color: var(--muted); text-decoration: underline; cursor: pointer; }
.slot-days { display: flex; gap: 8px; overflow-x: auto; margin: 0 0 24px; padding-bottom: 4px; scrollbar-width: thin; }
.slot-day { flex: none; display: flex; flex-direction: column; align-items: flex-start; gap: 2px; min-width: 96px; padding: 12px 14px; border: 0; background: var(--bg); font: inherit; color: var(--fg); text-align: left; cursor: pointer; box-shadow: inset 0 0 0 1px transparent; }
.slot-day:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.slot-day span { font-size: 12px; line-height: 16px; color: var(--muted); text-transform: capitalize; }
.slot-day b { font-size: 16px; line-height: 22px; font-weight: 600; }
.slot-day small { font-size: 12px; line-height: 16px; color: var(--muted); }
.slot-day[aria-selected="true"] { background: var(--fg); color: #fff; }
.slot-day[aria-selected="true"] span, .slot-day[aria-selected="true"] small { color: rgba(255, 255, 255, .65); }
.slot-times { display: grid; grid-template-columns: repeat(auto-fill, minmax(96px, 1fr)); gap: 8px; margin-bottom: 24px; }
.slot-time { padding: 12px 8px; border: 0; background: var(--bg); font: inherit; font-size: 14px; color: var(--fg); cursor: pointer; box-shadow: inset 0 0 0 1px transparent; }
.slot-time:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.slot-time[aria-pressed="true"] { background: var(--fg); color: #fff; }
.booking-status p { margin: 0 0 16px; font-size: 15px; line-height: 22px; }
.booking-card__fallback { margin: 24px 0 0; padding-top: 20px; border-top: 1px solid var(--divider); font-size: 13px; line-height: 19px; color: var(--muted); }
.booking-card [hidden] { display: none !important; }
.bk__aside { position: sticky; top: 110px; padding-top: 8px; }
.bk__title { font-size: 13px; line-height: 18px; color: var(--muted); padding-bottom: 14px; border-bottom: 1px solid var(--fg); }
.bk__list { list-style: none; margin: 0; padding: 0; counter-reset: bk; }
.bk__list li { counter-increment: bk; display: grid; grid-template-columns: 36px minmax(0, 1fr); padding: 16px 0; border-bottom: 1px solid var(--divider); font-size: 14px; line-height: 20px; }
.bk__list li::before { content: "0" counter(bk); color: var(--muted); font-size: 13px; }
.bk__person { display: flex; align-items: center; gap: 14px; margin-top: 24px; }
.bk__person img { width: 56px; height: 56px; object-fit: cover; flex: none; }
.bk__person p { margin: 0; font-size: 13px; line-height: 18px; color: var(--muted); }
.bk__person b { display: block; font-size: 15px; line-height: 20px; color: var(--fg); font-weight: 600; }
.bk__alt { margin: 20px 0 0; font-size: 14px; line-height: 20px; color: var(--muted); }
.bk__alt a { color: var(--fg); text-decoration: underline; }
/* contact */
.cform .contact-field { margin-bottom: 24px; }
.cform .contact-field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 0 16px; }
.cform .contact-field__label { display: block; margin-bottom: 12px; font-size: 15px; line-height: 20px; font-weight: 600; }
.cform input[type="text"], .cform input[type="email"], .cform input[type="tel"], .cform select, .cform textarea { display: block; width: 100%; padding: 15px 16px; border: 0; border-radius: 0; background: var(--bg); font: inherit; font-size: 15px; color: var(--fg); outline: 0; box-shadow: inset 0 0 0 1px transparent; -webkit-appearance: none; appearance: none; }
.cform select { background-image: linear-gradient(45deg, transparent 50%, var(--fg) 50%), linear-gradient(135deg, var(--fg) 50%, transparent 50%); background-position: calc(100% - 22px) 50%, calc(100% - 17px) 50%; background-size: 5px 5px; background-repeat: no-repeat; padding-right: 44px; }
.cform input:focus, .cform select:focus, .cform textarea:focus { box-shadow: inset 0 0 0 1px var(--fg); background-color: var(--card); }
.cform textarea { resize: vertical; min-height: 130px; line-height: 22px; }
.cform ::placeholder { color: #9a9a9a; }
.contact-form__consent { display: flex; gap: 12px; align-items: flex-start; margin: 4px 0 20px; font-size: 13px; line-height: 19px; color: var(--muted); cursor: pointer; }
.contact-form__consent input { flex: none; width: 18px; height: 18px; margin: 1px 0 0; accent-color: var(--fg); }
.contact-form__consent a { color: var(--fg); text-decoration: underline; }
.contact-field--captcha:has(.cf-turnstile:empty) { margin: 0; }
.contact-form__submit { display: inline-flex; align-items: center; justify-content: center; padding: 18px 28px; border: 0; background: var(--fg); color: #fff; font: inherit; font-size: 15px; font-weight: 500; cursor: pointer; }
.contact-form__status { margin: 14px 0 0; font-size: 14px; line-height: 20px; }
.cways { display: flex; flex-direction: column; }
.cway { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; border-bottom: 1px solid var(--divider); color: var(--fg); text-decoration: none; }
.cway span { display: flex; flex-direction: column; gap: 2px; font-size: 13px; line-height: 18px; color: var(--muted); min-width: 0; overflow-wrap: anywhere; }
.cway .square-btn { display: grid; color: var(--bg); font-size: 11px; line-height: 1; }
.cway b { font-size: 15px; line-height: 20px; color: var(--fg); font-weight: 600; }
/* plan du site */
.pgroup { display: grid; grid-template-columns: 280px minmax(0, 1fr); gap: 32px; padding: 32px 0; border-top: 1px solid var(--fg); }
.pgroup__l { margin: 0; font-size: 28px; line-height: 32px; font-weight: 600; letter-spacing: -0.03em; }
.pgroup__l span { display: block; margin-top: 8px; font-size: 13px; line-height: 18px; font-weight: 400; letter-spacing: 0; color: var(--muted); }
.pgroup__list { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 32px; }
.pgroup__list li { break-inside: avoid; padding: 10px 0; border-bottom: 1px solid var(--divider); font-size: 15px; line-height: 22px; }
.pgroup__list a { color: var(--fg); text-decoration: none; }
.pgroup__list a:hover { text-decoration: underline; }
/* affiliation */
.scards--4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.aest { margin-top: 40px; padding: 28px 32px; background: var(--card); max-width: 760px; }
.affiliate-estimator__row { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 32px; align-items: center; }
.affiliate-estimator__line { position: relative; height: 2px; margin: 34px 0 14px; background: var(--divider); --affiliate-pct: 10.5%; }
.affiliate-estimator__progress { position: absolute; left: 0; top: 0; height: 2px; width: var(--affiliate-pct); background: var(--fg); }
.affiliate-estimator__knob { position: absolute; top: 50%; left: var(--affiliate-pct); width: 18px; height: 18px; margin: -9px 0 0 -9px; background: var(--fg); pointer-events: none; }
.affiliate-estimator__range { position: absolute; left: -9px; right: -9px; top: -14px; width: calc(100% + 18px); height: 30px; margin: 0; opacity: 0; cursor: pointer; }
.affiliate-estimator__tag { position: absolute; bottom: 16px; left: var(--affiliate-pct); transform: translateX(-50%); white-space: nowrap; font-size: 13px; line-height: 18px; color: var(--muted); pointer-events: none; }
.affiliate-estimator__scale { position: relative; height: 18px; font-size: 12px; color: var(--muted); }
.affiliate-estimator__scale span { position: absolute; left: var(--p); transform: translateX(-50%); }
.affiliate-estimator__amount strong { display: block; font-size: 44px; line-height: 48px; font-weight: 300; letter-spacing: -1.5px; text-align: right; }
.affiliate-estimator__amount small { display: block; font-size: 13px; line-height: 18px; letter-spacing: 0; color: var(--muted); }
.cform__title { margin: 0 0 12px; }
.cform__lead { margin: 0 0 32px; }
.cform .affiliate-field { margin-bottom: 24px; }
.cform .affiliate-field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 0 16px; }
.cform .affiliate-field label { display: block; margin-bottom: 12px; font-size: 15px; line-height: 20px; font-weight: 600; }
.affiliate-consent { display: flex; gap: 12px; align-items: flex-start; margin: 4px 0 20px; font-size: 13px; line-height: 19px; color: var(--muted); cursor: pointer; }
.affiliate-consent input { flex: none; width: 18px; height: 18px; margin: 1px 0 0; accent-color: var(--fg); }
.affiliate-consent a { color: var(--fg); text-decoration: underline; }
.affiliate-submit { display: inline-flex; align-items: center; justify-content: center; padding: 18px 28px; border: 0; background: var(--fg); color: #fff; font: inherit; font-size: 15px; font-weight: 500; cursor: pointer; }
.affiliate-submit:disabled { opacity: .6; }
.affiliate-form__status { margin: 14px 0 0; font-size: 14px; line-height: 20px; }
@media (max-width: 960px) { .scards--4 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 600px) {
  .scards--4 { grid-template-columns: minmax(0, 1fr); }
  .aest { padding: 24px 20px; }
  .affiliate-estimator__row { grid-template-columns: minmax(0, 1fr); gap: 16px; }
  .affiliate-estimator__amount strong { text-align: left; }
  .cform .affiliate-field-row { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 960px) {
  .bk { grid-template-columns: minmax(0, 1fr); gap: 32px; }
  .bk__aside { position: static; }
  .pgroup { grid-template-columns: minmax(0, 1fr); gap: 16px; padding: 24px 0; }
}
@media (max-width: 600px) {
  .booking-card { padding: 28px 20px; }
  .cform .contact-field-row { grid-template-columns: minmax(0, 1fr); }
  .pgroup__list { columns: 1; }
  .ubtns .btn { flex: 1 1 100%; justify-content: center; }
}

/* ---- outils gratuits ---- */
.tool-sec { padding-top: 0; }
.tool-wrap { max-width: 900px; }
.tool-wrap--wide { max-width: none; }
.tool-card { background: var(--card); padding: 40px; }
.tool-form { display: flex; gap: 0; }
.tool-form input { flex: 1; min-width: 0; height: 56px; padding: 0 18px; border: 1px solid var(--fg); border-right: 0; background: #fff; font: inherit; font-size: 17px; color: var(--fg); border-radius: 0; }
.tool-form input:focus { outline: 2px solid var(--fg); outline-offset: -2px; }
.tool-form button, .tool-btn { height: 56px; padding: 0 26px; border: 1px solid var(--fg); background: var(--fg); color: #fff; font: inherit; font-size: 16px; font-weight: 500; cursor: pointer; border-radius: 0; white-space: nowrap; }
.tool-form button:hover, .tool-btn:hover { background: #000; }
.tool-form button:disabled { opacity: .5; cursor: wait; }
.tool-btn { height: 46px; padding: 0 20px; font-size: 15px; }
.tool-btn--ghost { background: #fff; color: var(--fg); }
.tool-btn--ghost:hover { background: var(--fg); color: #fff; }
.tool-hint, .tool-status { margin: 14px 0 0; font-size: 14px; line-height: 21px; color: var(--muted); }
.tool-label { margin: 0 0 10px; font-size: 14px; font-weight: 600; }
.tool-field { margin-top: 20px; }
.tool-field label { display: block; margin-bottom: 8px; font-size: 14px; font-weight: 600; }
.tool-field input, .tool-field textarea, .tool-llms-row input { width: 100%; min-width: 0; padding: 12px 13px; border: 1px solid var(--divider); background: #fff; font: inherit; font-size: 16px; color: var(--fg); border-radius: 0; }
.tool-field textarea { min-height: 96px; resize: vertical; }
.tool-field input:focus, .tool-field textarea:focus, .tool-llms-row input:focus { outline: 2px solid var(--fg); outline-offset: -1px; border-color: var(--fg); }
.tool-llms { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 40px; align-items: start; }
.tool-llms-fill { padding-bottom: 24px; margin-bottom: 4px; border-bottom: 1px solid var(--divider); }
.tool-llms-rows { display: grid; gap: 8px; margin-bottom: 12px; }
.tool-llms-row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr) auto 46px; gap: 6px; padding-bottom: 10px; border-bottom: 1px solid var(--divider); }
.tool-llms-row [data-k=desc] { grid-column: 1 / 4; }
.tool-llms-row select { height: 100%; min-height: 46px; padding: 0 10px; border: 1px solid var(--divider); background: #fff; font: inherit; font-size: 14px; border-radius: 0; }
.tool-icon-btn { width: 46px; height: 46px; border: 1px solid var(--divider); background: #fff; font-size: 20px; cursor: pointer; }
.tool-icon-btn:hover { border-color: var(--fg); }
.tool-llms-out { position: sticky; top: 96px; }
.tool-llms-out pre { margin: 0; min-height: 320px; max-height: 520px; overflow: auto; padding: 20px; background: #fff; border: 1px solid var(--divider); font: 13px/21px ui-monospace, SFMono-Regular, Menlo, monospace; white-space: pre-wrap; }
.tool-llms-actions { display: flex; gap: 8px; margin-top: 12px; }
.tool-loading { display: flex; gap: 16px; align-items: flex-start; margin-top: 28px; padding: 24px; background: #fff; }
.tool-loading ul { margin: 0; padding: 0; list-style: none; font-size: 15px; line-height: 28px; color: var(--muted); }
.tool-loading li::before { content: "○  "; }
.tool-loading li.is-done { color: var(--fg); }
.tool-loading li.is-done::before { content: "✓  "; }
.tool-spinner { width: 20px; height: 20px; margin-top: 4px; border: 2px solid var(--divider); border-top-color: var(--fg); border-radius: 50%; animation: tool-spin .8s linear infinite; }
@keyframes tool-spin { to { transform: rotate(360deg); } }
.tool-error { margin-top: 28px; padding: 20px 24px; background: #fff; border-left: 3px solid #c62828; font-size: 15px; }
.tool-error p { margin: 0; }
.tool-report { margin-top: 32px; }
.tool-report__url { margin: 0 0 20px; font-size: 15px; color: var(--muted); word-break: break-all; }
.tool-report__url strong { color: var(--fg); }
.tool-rings { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
.tool-ring { --c: var(--muted); display: flex; flex-direction: column; align-items: center; padding: 24px 8px; background: #fff; }
.tool-ring--good { --c: #1f7a3d; } .tool-ring--mid { --c: #b26a00; } .tool-ring--bad { --c: #c62828; }
.tool-ring__circle { display: grid; place-items: center; width: 92px; height: 92px; border-radius: 50%; background: radial-gradient(closest-side, #fff 84%, transparent 85% 100%), conic-gradient(var(--c) calc(var(--p) * 1%), #e6e6e6 0); }
.tool-ring__circle span { font-size: 30px; font-weight: 600; letter-spacing: -0.03em; }
.tool-ring__label { margin: 12px 0 0; font-size: 14px; color: var(--muted); text-align: center; }
.tool-verdict { display: flex; gap: 24px; align-items: center; padding: 8px 0; }
.tool-verdict .tool-ring { flex: none; width: 180px; }
.tool-verdict__text { margin: 0; font-size: 20px; line-height: 28px; font-weight: 500; letter-spacing: -0.02em; }
.tool-report__meta { margin: 16px 0 0; font-size: 14px; line-height: 22px; color: var(--muted); }
.tool-report__h { margin: 36px 0 12px; font-size: 22px; line-height: 28px; font-weight: 600; letter-spacing: -0.02em; }
.tool-checks { margin: 0; padding: 0; list-style: none; display: grid; gap: 2px; }
.tool-check { display: flex; gap: 14px; padding: 16px 18px; background: #fff; }
.tool-check__icon { flex: none; display: grid; place-items: center; width: 24px; height: 24px; font-size: 13px; font-weight: 700; color: #fff; background: var(--muted); }
.tool-check--ok .tool-check__icon { background: #1f7a3d; } .tool-check--warn .tool-check__icon { background: #b26a00; } .tool-check--bad .tool-check__icon { background: #c62828; }
.tool-check__title { margin: 1px 0 0; font-size: 15px; font-weight: 600; }
.tool-check__detail { margin: 4px 0 0; font-size: 14px; line-height: 21px; color: var(--muted); word-break: break-word; }
.tool-details { margin-top: 20px; }
.tool-details summary { cursor: pointer; font-size: 15px; font-weight: 600; padding: 12px 0; }
.tool-details h4 { margin: 20px 0 8px; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.tool-table-wrap { overflow-x: auto; background: #fff; }
.tool-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.tool-table th, .tool-table td { padding: 14px 16px; text-align: left; border-bottom: 1px solid var(--divider); vertical-align: top; }
.tool-table th { font-weight: 600; color: var(--muted); font-size: 13px; }
.tool-table td span { color: var(--muted); }
.tool-pill { display: inline-block; padding: 3px 10px; font-size: 13px; font-weight: 600; color: #fff; }
.tool-pill--ok { background: #1f7a3d; } .tool-pill--bad { background: #c62828; }
.tool-table td .tool-pill { color: #fff; }
.tool-report__next { margin: 16px 0 0; font-size: 15px; font-weight: 600; }
.tool-report__next a { text-decoration: underline; text-underline-offset: 4px; }
.tool-cta { margin-top: 36px; padding: 28px 32px; background: var(--fg); color: #fff; display: flex; gap: 24px; align-items: center; justify-content: space-between; }
.tool-cta p { margin: 0; font-size: 17px; line-height: 25px; max-width: 520px; }
.tool-cta .hero__btn { flex: none; display: inline-flex; align-items: center; height: 48px; padding: 0 22px; background: #fff; color: var(--fg); font-size: 15px; font-weight: 600; }
.tool-cta .hero__btn:hover { background: #e9e9e9; }
.serp-toggle { display: inline-flex; margin-bottom: 12px; border: 1px solid var(--fg); }
.serp-toggle button { padding: 10px 18px; border: 0; background: #fff; font: inherit; font-size: 14px; cursor: pointer; }
.serp-toggle button.is-active { background: var(--fg); color: #fff; }
.serp-preview { padding: 24px; background: #fff; border: 1px solid var(--divider); }
.serp-preview[data-device=mobile] { max-width: 400px; }
.serp-result { font-family: Arial, sans-serif; letter-spacing: 0; text-align: left; }
.serp-result__site { display: flex; align-items: center; gap: 11px; margin-bottom: 6px; }
.serp-result__favicon { flex: none; display: grid; place-items: center; width: 28px; height: 28px; background: #f1f3f4; border: 1px solid #dadce0; border-radius: 50%; color: #202124; font-size: 13px; font-weight: 700; }
.serp-result__name { display: block; color: #202124; font-size: 14px; line-height: 20px; }
.serp-result__url { display: block; color: #4d5156; font-size: 12px; line-height: 18px; word-break: break-all; }
.serp-result__title { margin: 0 0 4px; color: #1a0dab; font-size: 20px; line-height: 26px; font-weight: 400; }
.serp-preview[data-device=mobile] .serp-result__title { font-size: 18px; line-height: 24px; }
.serp-result__desc { margin: 0; color: #4d5156; font-size: 14px; line-height: 22px; }
.serp-meter { margin-top: 6px; }
.serp-meter__track { height: 4px; background: #e6e6e6; overflow: hidden; }
.serp-meter__track span { display: block; height: 100%; width: 0; background: #1f7a3d; transition: width .2s; }
.serp-meter[data-tone=warn] .serp-meter__track span { background: #b26a00; }
.serp-meter[data-tone=bad] .serp-meter__track span { background: #c62828; }
.serp-meter p { margin: 6px 0 0; font-size: 13px; color: var(--muted); }
.serp-meter[data-tone=bad] [data-advice] { color: #c62828; }
.scards--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.tgrid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.msd-visually-hidden { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }
@media (max-width: 960px) { .tool-llms { grid-template-columns: minmax(0, 1fr); } .tool-llms-out { position: static; } .tgrid--3, .scards--3 { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 600px) {
  .tool-card { padding: 20px; }
  .tool-form { flex-direction: column; }
  .tool-form input { flex: none; width: 100%; border-right: 1px solid var(--fg); border-bottom: 0; height: 52px; }
  .tool-form button { height: 52px; }
  .tool-rings { gap: 4px; } .tool-ring { padding: 16px 4px; } .tool-ring__circle { width: 68px; height: 68px; } .tool-ring__circle span { font-size: 22px; }
  .tool-verdict { flex-direction: column; align-items: stretch; } .tool-verdict .tool-ring { width: auto; }
  .tool-cta { flex-direction: column; align-items: flex-start; padding: 24px; }
  .tool-llms-row { grid-template-columns: minmax(0, 1fr) 46px; } .tool-llms-row [data-k=title], .tool-llms-row [data-k=url], .tool-llms-row [data-k=desc] { grid-column: 1 / -1; }
}
"""
