"""Dernières pages reprises de la V1 au modèle V2 : presse, recrutement, FAQ SEO, template landing page,
configurateur et kit partenaire Sedestral.

Le contenu (titres, textes, champs, actions Formspree, scripts, données structurées) vient de la page en ligne ;
seuls la mise en page et les styles changent.
"""
import os
import re

from v2_film import film_section
from v2_sectors import ROOT, esc
from v2_util import ARROW, L, MAIL, WA, bhero, faq_block, faq_items, first, live, section_of, text

TURNSTILE = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>'
TPL_YEAR = '2027'
KIT = 'kit/sedestral-4c8e1b'


def main_of(page):
    return page[page.index('<main'):page.index('</main>')]


def page_script(page, needle):
    """Script de la page d'origine qui contient `needle`."""
    for x in re.findall(r'<script(?![^>]*src)(?![^>]*ld\+json)[^>]*>(.*?)</script>', page, re.S):
        if needle in x:
            return x
    raise SystemExit(f'script introuvable : {needle}')


def labelled(form, names=None):
    """Ajoute un vrai libellé à chaque champ, tiré de son texte indicatif (« Nom * » -> « Nom »)."""
    names = names or {}

    def sub(m):
        tag, fid = m.group(0), first(r'\bid="([^"]+)"', m.group(0))
        ph = first(r'\bplaceholder="([^"]*)"', tag)
        if not ph or not fid:
            return tag
        lab = names.get(fid) or re.sub(r'\s*\*$', '', ph)
        opt = '' if ' required' in tag else ' <span>(facultatif)</span>'
        if fid not in names:
            tag = re.sub(r'\s*placeholder="[^"]*"', '', tag)
        else:
            tag = tag.replace(ph, re.sub(r'\s*\*$', '', ph))
        return f'<label class="ofield__l" for="{fid}">{lab}{opt}</label>{tag}'
    return re.sub(r'<(?:input|textarea)\b[^>]*>', sub, form)


def contact_aside(title=None):
    t = L['fr']
    ways = [(WA, 'WhatsApp', t['wa_d']), (f'mailto:{MAIL}', MAIL, t['mail_d'])]
    lst = ''.join(
        f'<a class="cway" href="{esc(u)}"{" target=_blank rel=noopener" if u.startswith("https") else ""}>'
        f'<span><b>{esc(n)}</b>{esc(d)}</span>{ARROW}</a>' for u, n, d in ways)
    return f'<div class="qaside__title">{esc(title or t["other_ways"])}</div><div class="cways">{lst}</div>'


# ------------------------------------------------------------------ presse
def p_presse(sh):
    m = main_of(live('presse'))
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    lead = text(first(r'</h1>\s*<p[^>]*>(.*?)</p>', m))
    cards = []
    for a in re.findall(r'<article class="press-card">(.*?)</article>', m, re.S):
        img = first(r'<img(.*?)>', a)
        src, alt = first(r'src="([^"]+)"', img), first(r'alt="([^"]*)"', img)
        w, h = first(r'width="(\d+)"', img), first(r'height="(\d+)"', img)
        kind = first(r'press-card__logo--(\w+)', img)
        href = first(r'<a class="press-card__cta" href="([^"]+)"', a)
        ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
        logo = (f'<img class="pcard__img pcard__img--{kind}" src="{esc(src)}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
                if 'msd-media.com' in src else f'<b class="pcard__name">{esc(alt)}</b>')  # pas de logo chargé depuis un autre site
        cards.append(f"""<a class="pcard" href="{esc(href)}"{ext}>
          <span class="pcard__logo">{logo}</span>
          <time class="pcard__date" datetime="{first(r'datetime="([^"]+)"', a)}">{text(first(r'<time[^>]*>(.*?)</time>', a))}</time>
          <h2 class="pcard__title">{esc(text(first(r'<h2[^>]*>(.*?)</h2>', a)))}</h2>
          <p>{esc(text(first(r'<p class="press-card__excerpt">(.*?)</p>', a)))}</p>
          <span class="pcard__foot"><span>{esc(text(first(r'<a class="press-card__cta"[^>]*>(.*?)</a>', a)))}</span>{ARROW}</span>
        </a>""")
    cta = first(r'<p class="press-pitch-deck-cta__text">(.*?)</p>', m)
    q, rest = re.match(r'\s*(.*?\?)\s*(.*)', cta, re.S).groups()
    btn = re.search(r'<a class="[^"]*press-pitch-deck-cta__btn" ([^>]*)>(.*?)</a>', m, re.S)
    return [bhero('Presse', esc(h1), esc(lead), (str(len(cards)), 'publications')),
            f"""<section class="sec" id="articles-presse" style="padding-top: 16px">
    <div class="wrap"><div class="pcards">{''.join(cards)}</div></div>
  </section>""",
            f"""<section class="sec sec--white" id="contact-presse">
    <div class="wrap pdeck">
      <h2 class="h2">{text(q)}</h2>
      <div><p class="t17 muted">{rest.strip()}</p><a class="btn btn--dark" {btn.group(1)}>{text(btn.group(2))}</a></div>
    </div>
  </section>""", sh.sec(sid='contact')]


# ------------------------------------------------------------------ recrutement
def p_recrutement(sh):
    m = main_of(live('recrutement'))
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    form = first(r'(<form\b.*?</form>)', m)
    offers = re.findall(r'<button[^>]*data-offer="([^"]+)"', m)
    chips = ''.join(f'<button type="button" class="booking-goal" data-offer="{esc(o)}" aria-pressed="{"true" if i == 0 else "false"}">{esc(o)}</button>'
                    for i, o in enumerate(offers))
    # le choix du poste se fait avec les boutons ; la liste d'origine reste dans le formulaire, masquée
    form = re.sub(r'<div class="recruit-field">\s*<select', '<div class="recruit-field" hidden>\n          <select', form)
    form = labelled(form).replace('class="recruit-submit"', 'class="contact-form__submit"')
    # valeurs : la section de /a-propos/ telle quelle (cartes alternées, icônes en points animées comme les mains de l'accueil)
    from v2_pages import p_apropos
    about = '\n'.join(x for x in p_apropos(sh) if x)
    vals = next(x for x in re.findall(r'<section\b.*?</section>', about, re.S) if 'class="avals"' in x).replace('<section class="sec">', '<section class="sec" id="valeurs">', 1)
    vals_js = '\n'.join(re.findall(r'<script type="application/json" id="vd-[^"]+">.*?</script>', about, re.S)
                        + [x for x in re.findall(r'<script>.*?</script>', about, re.S) if 'canvas[data-vd]' in x])
    assert vals.count('data-vd=') == 4 and vals_js.count('id="vd-') == 4
    js = """<script>
(function () {
  var sel = document.getElementById('poste'), chips = document.querySelectorAll('[data-offer]');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      sel.value = c.getAttribute('data-offer');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
    });
  });
})();
</script>"""
    return [bhero('Recrutement', esc(h1), ''),
            f"""<section class="sec" id="candidature" style="padding-top: 8px">
    <div class="wrap qwrap">
      <div class="qform cform"><div class="ofield__l">Postes ouverts</div><div class="booking-goals" role="group" aria-label="Postes ouverts">{chips}</div>{form}</div>
      <aside class="qaside">{contact_aside()}</aside>
    </div>
  </section>""",
            vals, film_section(), sh.sec(sid='avis'), js, vals_js]


# ------------------------------------------------------------------ FAQ SEO
def p_faq_seo(sh):
    page = live('faq-seo')
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', page))
    h1 = re.sub(r':(?=\S)', ': ', h1)
    lead = text(first(r'data-scroll-manifesto-text[^>]*>(.*?)</p>', page))
    items = faq_items(page)
    return [bhero('Ressources MSD Media', esc(h1), esc(lead), (str(len(items)), 'réponses essentielles')),
            faq_block(items, text(first(r'<section class="faq".*?<h2[^>]*>(.*?)</h2>', page))),
            sh.sec(sid='realisations'), sh.sec(sid='process'), sh.sec(sid='avis'), sh.sec(sid='contact')]


# ------------------------------------------------------------------ template landing page
def p_template(sh):
    page = live('template-landing-page')
    m = main_of(page)
    kicker = text(first(r'<p class="section-tag[^"]*"[^>]*>(.*?)</p>', m))
    h1 = text(first(r'data-i18n="tpl_title_a">(.*?)</span>', m))
    lead = text(first(r'<p class="tpl-lead"[^>]*>(.*?)</p>', m))
    form = labelled(first(r'(<form class="contact-form.*?</form>)', m), {'tpl-email': 'E-mail'})
    form = re.sub(r'\sdata-i18n="[^"]*"', '', form)
    done = first(r'(<div class="tpl-success".*?</div>)', m).replace('hero__btn hero__btn--primary', 'btn btn--dark btn--sm')
    done = re.sub(r'\sdata-i18n="[^"]*"', '', done)
    # le PDF 2027 (lab/v2-template/build.py) ; son adresse n'est posée sur le lien de secours qu'après l'envoi du formulaire
    done = re.sub(r'href="[^"]*\.pdf"', 'href="#"', done)
    js = page_script(page, 'template-form')
    old_pdf = "'https://msd-media.com/assets/downloads/template-landing-page-conversion-'"
    assert old_pdf in js
    js = js.replace(old_pdf, f"'/assets/downloads/template-landing-page-{TPL_YEAR}-'")
    get = ["Les 9 sections d'une page qui convertit, dans l'ordre", "Ce qu'il faut écrire dans chacune", "L'emplacement des 3 appels à l'action"]
    lst = ''.join(f'<li><i class="fa-solid fa-check" aria-hidden="true"></i>{esc(x)}</li>' for x in get)
    return [bhero(kicker, f'{esc(h1)} {TPL_YEAR}', esc(lead), ('9', "sections, dans l'ordre")),
            f"""<section class="sec" id="telecharger" style="padding-top: 8px">
    <div class="wrap tplw">
      <div class="tplw__l"><div class="qform cform">{form}{done}</div><ul class="tplw__get">{lst}</ul></div>
      <figure class="tplw__img"><img src="/assets/img/template-landing-page-{TPL_YEAR}-flou.webp" alt="Aperçu flouté du template de landing page {TPL_YEAR}" width="1000" height="3097" fetchpriority="high" decoding="async">
        <figcaption class="tlock"><b>Débloquez le template complet</b><span>Indiquez votre prénom et votre e-mail, le PDF se télécharge aussitôt.</span><label class="btn btn--dark btn--sm" for="tpl-prenom">Recevoir le template</label></figcaption></figure>
    </div>
  </section>""", sh.sec(sid='realisations'), sh.sec(sid='avis'), sh.sec(sid='contact'),
            TURNSTILE, f'<script>{js}</script>']


# ------------------------------------------------------------------ configurateur
def p_configurateur(sh):
    page = live('configurateur')
    m = main_of(page)
    h1 = text(first(r'<h1[^>]*>(.*?)</h1>', m))
    lead = text(first(r'<meta name="description" content="([^"]*)"', page)).split('. ')[-1]
    b0 = m.index('<div class="builder-layout"')
    tool = m[b0:]
    depth, end = 0, None
    for t in re.finditer(r'<(/?)div\b', tool):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            end = tool.index('>', t.start()) + 1
            break
    tool = tool[:end]
    tool = re.sub(r'\sstyle="[^"]*"', '', tool)
    tool = re.sub(r'<a href="([^"]+)" class="contact-button">\s*<span class="cta-text">.*?</span>\s*</a>',
                  r'<a href="\1" class="btn btn--dark btn--sm">Réserver un appel</a>', tool, flags=re.S)
    js = page_script(page, 'data-config-modal')
    # couleur d'accent de départ : l'encre de la charte au lieu du bleu de la V1
    tool, js = tool.replace('#1b44fe', '#0f0f0f'), js.replace('#1b44fe', '#0f0f0f')
    btns = ('<div class="ubtns"><a class="btn btn--dark btn--sm" href="#builder-editor">Visualisez mon site web</a>'
            '<a class="btn btn--outline btn--sm" href="/reserver-un-appel/">Réserver un appel</a></div>')
    return [bhero('Configurateur', esc(h1), esc(lead), None, btns),
            f'<section class="sec" style="padding-top: 8px"><div class="wrap">{tool}</div></section>',
            sh.sec(sid='realisations'), sh.sec(sid='avis'), sh.sec(sid='contact'), f'<script>{js}</script>']


# ------------------------------------------------------------------ kit partenaire (page privée)
def p_kit(sh):
    page = live(KIT)
    m, kit_id = main_of(page), first(r'<body[^>]*data-kit="([^"]+)"', page)
    assert kit_id
    h = section_of(m, 'kit-hero')
    act = first(r'<div class="kit-actions">(.*?)</div>', h)
    body = m[m.index('</section>') + len('</section>'):]
    # l'article à copier garde ses liens complets vers msd-media.com : il est remis tel quel après la réécriture des liens
    for i, pat in enumerate((r'<article class="kit-article".*?</article>', r'<textarea[^>]*id="kit-html".*?</textarea>')):
        body, n = re.subn(pat, f'<!--KIT-RAW-{i}-->', body, count=1, flags=re.S)
        assert n == 1, pat
    body = kit_btns(body)
    return [bhero(text(first(r'<p class="kit-tag">(.*?)</p>', h)), esc(text(first(r'<h1[^>]*>(.*?)</h1>', h))),
                  esc(text(first(r'<p class="kit-lead">(.*?)</p>', h))), None, f'<div class="ubtns">{kit_btns(act)}</div>'),
            f'<section class="sec" style="padding-top: 8px"><div class="wrap kit">{body}</div></section>',
            f'<script>document.body.dataset.kit = "{kit_id}";</script>',
            '<script src="/kit/kit.js" defer></script>']


def kit_btns(s):
    return s.replace('kit-btn kit-btn--primary', 'btn btn--dark btn--sm kit-btn').replace('kit-btn kit-btn--ghost', 'btn btn--outline btn--sm kit-btn')


def finish(slug, dst):
    """Styles propres à ces pages (pas dans la feuille commune, pour ne pas alourdir les autres)."""
    s = open(dst, encoding='utf-8').read().replace('</head>', '<style>' + CSS + '</style>\n</head>', 1)
    open(dst, 'w', encoding='utf-8').write(s)
    if slug == KIT:
        restore_kit(dst)
    if slug == 'template-landing-page':  # fil d'Ariane automatique faux en V1 (« Contact ») ; la page en a déjà un bon
        s = open(dst, encoding='utf-8').read()
        s, n = re.subn(r'<script id="schema-breadcrumb-auto"[^>]*>.*?</script>\s*', '', s, flags=re.S)
        assert s.count('"BreadcrumbList"') == 1
        open(dst, 'w', encoding='utf-8').write(s)


def structure_images(out):
    """Pages d'offre landing page : maquette 2027 sans les conseils, à la place de l'ancien template lisible en entier."""
    n = 0
    for slug in ('creation-landing-page', 'en/landing-page-design'):
        p = os.path.join(out, slug, 'index.html')
        s = open(p, encoding='utf-8').read()
        t = re.sub(r'<img\b[^>]*template-landing-page-apercu\.webp[^>]*>', lambda m: re.sub(r'height="\d+"', 'height="1250"', re.sub(r'width="\d+"', 'width="1000"', m.group(0)))
                   .replace('template-landing-page-apercu.webp', f'template-landing-page-{TPL_YEAR}-structure.webp'), s)
        assert t != s, slug
        open(p, 'w', encoding='utf-8').write(t)
        n += 1
    return n


def restore_kit(dst):
    """Remet l'article et son HTML d'origine, liens absolus compris, dans la page du kit."""
    m = main_of(live(KIT))
    raw = [first(r'(<article class="kit-article".*?</article>)', m), first(r'(<textarea[^>]*id="kit-html".*?</textarea>)', m)]
    raw[0] = re.sub(r'src="(?:images/)+', f'src="/{KIT}/images/', raw[0])  # en V1, « images/images/ » : images cassées
    s = open(dst, encoding='utf-8').read()
    for i, r in enumerate(raw):
        assert s.count(f'<!--KIT-RAW-{i}-->') == 1
        s = s.replace(f'<!--KIT-RAW-{i}-->', r)
    open(dst, 'w', encoding='utf-8').write(s)


PAGES = {
    'presse': p_presse, 'recrutement': p_recrutement, 'faq-seo': p_faq_seo,
    'template-landing-page': p_template, 'configurateur': p_configurateur, KIT: p_kit,
}


CSS = r"""
/* ---- presse, recrutement, template, configurateur, kit (lab/v2_old.py) ---- */
.pcards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.pcard { display: flex; flex-direction: column; min-height: 380px; padding: 32px; background: var(--card); color: var(--fg); text-decoration: none; }
.pcard__logo { display: flex; align-items: center; height: 72px; margin-bottom: 40px; }
.pcard__img { width: auto; height: auto; max-width: 180px; max-height: 72px; object-fit: contain; }
.pcard__img--maxime { filter: brightness(0); }
.pcard__name { font-size: 24px; line-height: 28px; font-weight: 600; letter-spacing: -0.03em; }
.pcard__date { font-size: 13px; line-height: 18px; color: var(--muted); }
.pcard__title { margin: 8px 0 12px; font-size: 28px; line-height: 32px; font-weight: 600; letter-spacing: -0.03em; text-wrap: balance; }
.pcard p { margin: 0 0 32px; max-width: 520px; font-size: 15px; line-height: 22px; color: var(--muted); }
.pcard__foot { display: flex; align-items: center; justify-content: space-between; margin-top: auto; font-size: 14px; line-height: 20px; }
.pcard .square-btn { background: transparent; color: var(--fg); box-shadow: inset 0 0 0 1px var(--divider); }
.pcard:hover .square-btn, .pcard:focus-visible .square-btn { background: var(--fg); color: var(--bg); box-shadow: none; }
.pdeck { display: grid; grid-template-columns: 1fr 1fr; gap: 32px 64px; align-items: start; }
.pdeck .h2 { margin: 0; }
.pdeck p { margin: 0 0 28px; }
.pdeck p a { color: var(--fg); text-decoration: underline; text-underline-offset: 3px; overflow-wrap: anywhere; }
.ofield__l { display: block; margin-bottom: 12px; font-size: 15px; line-height: 20px; font-weight: 600; }
.ofield__l span { font-weight: 400; color: var(--muted); }
.cform input[type="url"] { display: block; width: 100%; padding: 15px 16px; border: 0; border-radius: 0; background: var(--bg); font: inherit; font-size: 15px; color: var(--fg); outline: 0; box-shadow: inset 0 0 0 1px transparent; }
.recruit-field { margin-bottom: 24px; }
.recruit-field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 0 16px; }
.cform [hidden] { display: none !important; }
.tplw { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 16px; align-items: stretch; }
.tplw__l { align-self: start; position: sticky; top: 90px; }
.tplw__get { display: grid; gap: 12px; margin: 24px 0 0; padding: 0; list-style: none; font-size: 15px; line-height: 22px; }
.tplw__get li { display: flex; align-items: baseline; gap: 12px; padding-bottom: 12px; border-bottom: 1px solid var(--divider); } .tplw__get i { font-size: 12px; }
.tplw__img { position: relative; margin: 0; height: 860px; overflow: hidden; box-shadow: inset 0 0 0 1px var(--divider); }
.tplw__img img { display: block; width: 100%; height: auto; }
.tplw__img::after { content: ""; position: absolute; inset: 0; box-shadow: inset 0 0 0 1px var(--divider); pointer-events: none; }
.tlock { position: absolute; left: 50%; bottom: 130px; transform: translateX(-50%); display: flex; flex-direction: column; align-items: flex-start; gap: 8px; width: min(380px, calc(100% - 32px)); padding: 28px; background: var(--card); box-shadow: 0 0 0 1px var(--divider); }
.tlock b { font-size: 22px; line-height: 26px; font-weight: 600; letter-spacing: -0.03em; } .tlock span { font-size: 15px; line-height: 22px; color: var(--muted); } .tlock .btn { margin-top: 12px; cursor: pointer; }
.tplw:has(#template-success:not([hidden])) .tlock { display: none; }
.tpl-success__title { margin: 0 0 8px; font-size: 28px; line-height: 32px; font-weight: 600; letter-spacing: -0.03em; }
.tpl-success__text { margin: 0 0 24px; font-size: 15px; line-height: 22px; color: var(--muted); }
/* configurateur */
.builder-layout { display: grid; grid-template-columns: 340px minmax(0, 1fr); gap: 16px; align-items: start; scroll-margin-top: 90px; }
.builder-controls { background: var(--card); padding: 28px; }
.ctrl-section-title { margin: 28px 0 16px; padding-top: 24px; border-top: 1px solid var(--divider); font-size: 17px; line-height: 22px; font-weight: 600; letter-spacing: -0.02em; }
.ctrl-section-title:first-child { margin-top: 0; padding-top: 0; border-top: 0; }
.cfg-format-choices { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
.cfg-format-choice { padding: 0; border: 0; background: var(--bg); font: inherit; color: var(--fg); text-align: left; cursor: pointer; }
.cfg-format-choice:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.cfg-format-choice.is-active { background: var(--fg); color: #fff; }
.cfg-format-choice__label { display: block; padding: 0 8px 10px; font-size: 12px; line-height: 16px; }
.cfg-format-preview { display: flex; flex-direction: column; justify-content: center; gap: 4px; height: 76px; padding: 10px 8px; }
.cfg-format-preview--split, .cfg-format-preview--editorial { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; align-items: center; }
.cfg-format-preview--centered { align-items: center; }
.cfg-format-col { display: flex; flex-direction: column; gap: 4px; }
.cfg-skeleton { display: block; height: 4px; background: currentColor; opacity: .3; }
.cfg-skeleton--badge { width: 40%; } .cfg-skeleton--line-lg { width: 90%; height: 6px; opacity: .7; } .cfg-skeleton--line-md { width: 72%; } .cfg-skeleton--line-sm { width: 56%; }
.cfg-skeleton--cta { width: 44%; height: 9px; opacity: 1; } .cfg-skeleton--visual { width: 100%; height: 44px; opacity: .2; }
.ctrl-group { margin-bottom: 16px; }
.ctrl-group > div { display: flex; align-items: center; gap: 8px; }
.ctrl-label { display: block; margin-bottom: 8px; font-size: 14px; line-height: 20px; font-weight: 600; }
.ctrl-input { display: block; width: 100%; padding: 12px 13px; border: 0; border-radius: 0; background: var(--bg); font: inherit; font-size: 15px; line-height: 21px; color: var(--fg); outline: 0; resize: vertical; }
.ctrl-input:focus { box-shadow: inset 0 0 0 1px var(--fg); background: var(--card); }
.ctrl-colors { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.ctrl-color-item { display: flex; align-items: center; gap: 10px; padding: 10px 12px; background: var(--bg); font-size: 14px; line-height: 20px; }
.ctrl-color-item label { flex: 1; cursor: pointer; }
.ctrl-color-item input { flex: none; width: 24px; height: 24px; padding: 0; border: 1px solid var(--divider); border-radius: 0; background: none; cursor: pointer; }
.ctrl-color-item input::-webkit-color-swatch-wrapper { padding: 0; } .ctrl-color-item input::-webkit-color-swatch { border: 0; border-radius: 0; }
.ctrl-file-label { position: relative; flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px; padding: 13px; background: var(--bg); font-size: 14px; line-height: 20px; cursor: pointer; }
.ctrl-file-label:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.ctrl-file-label:focus-within { box-shadow: inset 0 0 0 2px var(--fg); }
.ctrl-file-label input { position: absolute; width: 1px; height: 1px; opacity: 0; }
.ctrl-preview-thumb { display: none; width: 46px; height: 46px; object-fit: contain; background: var(--bg); }
.ctrl-preview-thumb.visible { display: block; }
.ctrl-cta-box { margin-top: 28px; padding-top: 24px; border-top: 1px solid var(--divider); }
.ctrl-cta-box p { margin: 0 0 14px; font-size: 15px; line-height: 20px; font-weight: 600; }
.ctrl-cta-box .btn { width: 100%; }
.builder-preview { position: sticky; top: 90px; min-width: 0; }
.preview-frame { background: var(--card); }
.preview-browser-bar { display: flex; align-items: center; gap: 16px; padding: 12px 16px; background: var(--fg); }
.preview-browser-dots { display: flex; gap: 6px; } .preview-browser-dots span { width: 8px; height: 8px; background: rgba(255, 255, 255, .35); }
.preview-browser-url { font-size: 13px; line-height: 18px; color: rgba(255, 255, 255, .7); }
.tmpl-wrap { --tmpl-soft: color-mix(in srgb, var(--tmpl-text) 60%, var(--tmpl-bg)); --tmpl-line: color-mix(in srgb, var(--tmpl-text) 14%, var(--tmpl-bg)); background: var(--tmpl-bg); color: var(--tmpl-text); }
.tmpl-nav { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 18px 32px; border-bottom: 1px solid var(--tmpl-line); }
.tmpl-logo-img { display: none; height: 32px; width: auto; max-width: 160px; object-fit: contain; } .tmpl-logo-img.visible { display: block; }
.tmpl-logo-text { font-size: 17px; font-weight: 600; letter-spacing: -0.03em; } .tmpl-logo-text.hidden { display: none; }
.tmpl-nav-links { display: flex; gap: 24px; font-size: 14px; color: var(--tmpl-soft); }
.tmpl-btn { border: 0; padding: 14px 20px; font: inherit; font-size: 14px; line-height: 18px; cursor: default; }
.tmpl-btn--nav { padding: 10px 16px; font-size: 13px; }
.tmpl-btn--nav, .tmpl-btn--primary { background: var(--tmpl-btn-bg); color: var(--tmpl-btn-text); }
.tmpl-btn--ghost { background: transparent; color: var(--tmpl-text); box-shadow: inset 0 0 0 1px var(--tmpl-line); }
.tmpl-hero { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; min-height: 540px; padding: 48px 32px; }
.tmpl-hero-content { display: flex; flex-direction: column; align-items: flex-start; gap: 18px; min-width: 0; }
.tmpl-badge { display: inline-flex; align-items: center; gap: 8px; padding: 7px 12px; font-size: 13px; line-height: 18px; color: var(--tmpl-accent); background: color-mix(in srgb, var(--tmpl-accent) 8%, var(--tmpl-bg)); }
.tmpl-badge-dot { width: 7px; height: 7px; background: var(--tmpl-accent); }
.tmpl-h1 { margin: 0; font-size: 36px; line-height: 40px; font-weight: 600; letter-spacing: -0.03em; color: var(--tmpl-text); overflow-wrap: anywhere; }
.tmpl-subtitle { margin: 0; max-width: 460px; font-size: 15px; line-height: 23px; color: var(--tmpl-soft); overflow-wrap: anywhere; }
.tmpl-actions { display: flex; flex-wrap: wrap; gap: 8px; }
.tmpl-proof { display: flex; align-items: center; gap: 10px; font-size: 13px; color: var(--tmpl-soft); }
.tmpl-proof-avatars { display: flex; gap: 3px; } .tmpl-proof-avatar { width: 22px; height: 22px; background: var(--tmpl-line); }
.tmpl-hero-visual { min-width: 0; width: 100%; }
.tmpl-img-placeholder { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; aspect-ratio: 4 / 3; background: var(--tmpl-line); color: var(--tmpl-soft); font-size: 13px; }
.tmpl-img-placeholder.hidden { display: none; }
.tmpl-hero-img { display: none; width: 100%; max-height: 420px; object-fit: cover; } .tmpl-hero-img.visible { display: block; }
.tmpl-wrap[data-format="centered"] .tmpl-hero { grid-template-columns: minmax(0, 1fr); justify-items: center; }
.tmpl-wrap[data-format="centered"] .tmpl-hero-content { align-items: center; text-align: center; max-width: 620px; }
.tmpl-wrap[data-format="centered"] .tmpl-img-placeholder { aspect-ratio: 21 / 9; }
.tmpl-wrap[data-format="editorial"] .tmpl-hero { grid-template-columns: .85fr 1.15fr; }
.tmpl-wrap[data-format="editorial"] .tmpl-hero-content { order: 2; }
/* kit partenaire */
.kit { display: grid; gap: 16px; }
.kit-card { min-width: 0; padding: 40px; background: var(--card); }
.kit-card h2 { margin: 0 0 20px; font-size: 28px; line-height: 32px; font-weight: 600; letter-spacing: -0.03em; }
.kit-muted { margin: -8px 0 24px; font-size: 15px; line-height: 22px; color: var(--muted); }
.kit-message { display: flex; gap: 28px; align-items: flex-start; }
.kit-message__photo { flex: none; width: 96px; height: 96px; object-fit: cover; }
.kit-message p { margin: 0 0 14px; max-width: 760px; font-size: 17px; line-height: 26px; } .kit-message .kit-message__sign { margin: 20px 0 0; font-size: 15px; font-weight: 600; }
.kit-steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; margin: 0; padding: 0; list-style: none; }
.kit-steps li { display: flex; align-items: center; gap: 12px; padding: 18px; background: var(--bg); color: var(--muted); font-size: 15px; line-height: 20px; }
.kit-steps li::before { content: ""; flex: none; width: 14px; height: 14px; box-shadow: inset 0 0 0 1px var(--muted); }
.kit-steps li.is-done { color: var(--fg); } .kit-steps li.is-done::before { background: var(--fg); box-shadow: none; }
.kit-listing { display: grid; grid-template-columns: 320px minmax(0, 1fr); gap: 32px; align-items: center; color: var(--fg); text-decoration: none; }
.kit-listing img { display: block; width: 100%; height: auto; }
.kit-listing p { margin: 0 0 10px; font-size: 15px; line-height: 22px; color: var(--muted); }
.kit-listing .kit-listing__title { font-size: 20px; line-height: 26px; font-weight: 600; letter-spacing: -0.02em; color: var(--fg); } .kit-listing .kit-link { margin: 16px 0 0; color: var(--fg); text-decoration: underline; text-underline-offset: 3px; }
.kit-rank { display: inline-block; padding: 1px 8px; background: var(--fg); color: #fff; }
.kit-field { padding: 18px 0; border-top: 1px solid var(--divider); }
.kit-field__head { display: flex; justify-content: space-between; gap: 16px; margin-bottom: 8px; font-size: 13px; line-height: 18px; color: var(--muted); }
.kit-field__row { display: flex; align-items: center; justify-content: space-between; gap: 24px; }
.kit-field__value { min-width: 0; font-family: inherit; font-size: 15px; line-height: 22px; overflow-wrap: anywhere; }
.kit-btn { flex: none; } .kit-btn.is-copied { background: var(--fg); color: #fff; }
.kit-images { display: grid; gap: 8px; }
.kit-image { display: grid; grid-template-columns: 280px minmax(0, 1fr); gap: 28px; padding: 20px; background: var(--bg); }
.kit-image > img { display: block; width: 100%; height: auto; }
.kit-image__body p { margin: 0 0 6px; } .kit-image__meta { font-size: 13px; line-height: 18px; color: var(--muted); } .kit-image__file { font-size: 15px; font-weight: 600; overflow-wrap: anywhere; }
.kit-image .kit-field { margin-top: 12px; }
.kit-downloads, .kit-actions { display: flex; flex-wrap: wrap; gap: 8px; }
.kit-article-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 24px; } .kit-article-head h2 { margin: 0; }
.kit-article { max-height: 720px; overflow: auto; padding: 40px; background: var(--bg); }
.kit-article h1 { margin: 0 0 20px; font-size: 32px; line-height: 38px; font-weight: 600; letter-spacing: -0.03em; } .kit-article h2 { margin: 36px 0 12px; font-size: 24px; line-height: 30px; } .kit-article h3 { margin: 24px 0 10px; font-size: 18px; line-height: 24px; font-weight: 600; }
.kit-article p, .kit-article li { font-size: 16px; line-height: 26px; } .kit-article p { margin: 0 0 14px; } .kit-article ul, .kit-article ol { margin: 0 0 14px; padding-left: 22px; } .kit-article a { text-decoration: underline; }
.kit-article figure { margin: 24px 0; } .kit-article img { display: block; max-width: 100%; height: auto; } .kit-article figcaption { margin-top: 8px; font-size: 13px; color: var(--muted); }
.kit-article table { display: block; overflow-x: auto; border-collapse: collapse; margin: 0 0 20px; font-size: 14px; line-height: 20px; } .kit-article th, .kit-article td { padding: 10px 12px; border: 1px solid var(--divider); text-align: left; vertical-align: top; }
.kit-hidden { position: absolute; left: -9999px; width: 1px; height: 1px; }
.kit-form { display: flex; gap: 0; } .kit-form--stack { flex-direction: column; align-items: flex-start; gap: 16px; }
.kit-form input, .kit-form textarea { flex: 1; width: 100%; min-width: 0; padding: 15px 16px; border: 0; border-radius: 0; background: var(--bg); font: inherit; font-size: 15px; line-height: 22px; color: var(--fg); outline: 0; }
.kit-form input:focus, .kit-form textarea:focus { box-shadow: inset 0 0 0 1px var(--fg); }
.kit-form__status { margin: 14px 0 0; font-size: 14px; line-height: 20px; } .kit-form__status:empty { display: none; } .kit-form__status.is-error { color: #9b2c2c; }
@media (max-width: 1100px) { .builder-layout { grid-template-columns: minmax(0, 1fr); } .builder-preview { position: static; order: -1; } }
@media (max-width: 960px) { .pdeck, .tplw { grid-template-columns: minmax(0, 1fr); } .tplw__l { position: static; } .kit-steps { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 767px) {
  .pcards { grid-template-columns: minmax(0, 1fr); gap: 8px; } .pcard { min-height: 0; padding: 24px; } .pcard__logo { margin-bottom: 24px; } .pcard__title { font-size: 24px; line-height: 28px; }
  .tplw__img { height: 640px; } .tlock { bottom: 90px; } .recruit-field-row { grid-template-columns: minmax(0, 1fr); }
  .builder-controls { padding: 24px 20px; } .tmpl-nav { padding: 14px 16px; } .tmpl-nav-links { display: none; }
  .tmpl-hero, .tmpl-wrap[data-format="editorial"] .tmpl-hero { grid-template-columns: minmax(0, 1fr); gap: 28px; min-height: 0; padding: 32px 16px; } .tmpl-h1 { font-size: 28px; line-height: 32px; }
  .tmpl-wrap[data-format="editorial"] .tmpl-hero-content { order: 0; } .tmpl-wrap[data-format="editorial"] .tmpl-hero-visual { order: -1; }
  .kit-card { padding: 24px 20px; } .kit-message { flex-direction: column; } .kit-listing, .kit-image { grid-template-columns: minmax(0, 1fr); gap: 20px; }
  .kit-field__row { flex-direction: column; align-items: stretch; gap: 12px; } .kit-form { flex-direction: column; gap: 8px; } .kit-form .btn { width: 100%; } .kit-article { padding: 20px; }
}
"""
