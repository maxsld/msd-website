"""Template de landing page à télécharger (PDF français et anglais) au design V2, et ses images pour le site.

    python3 lab/v2-template/build.py      (Playwright de node_modules, Chrome installé)

Sorties : assets/downloads/template-landing-page-2027-{fr,en}.pdf
          assets/img/template-landing-page-2027-flou.webp       aperçu flouté de /template-landing-page/ (vrais pixels flous)
          assets/img/template-landing-page-2027-structure.webp  maquette seule, sans les conseils (pages d'offre landing page)
"""
import base64
import html as H
import os
import re
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
esc = H.escape
YEAR = '2027'

T = {
    'fr': {
        'title': 'Le template landing page', 'lead': "Les 9 sections d'une page qui convertit, dans l'ordre. À gauche, le rôle de chacune et ce qu'il faut y écrire.",
        'legend': "Emplacement d'un appel à l'action", 'write': 'À écrire', 'cta': 'Votre action', 'more': 'En savoir plus', 'logo': 'Votre logo',
        'notes': [
            ('Barre de navigation', "Un logo, deux ou trois liens et un bouton. Chaque lien en trop est une sortie de la page.", "Le bouton reprend l'action principale, avec les mêmes mots partout."),
            ("Captez l'attention tout de suite", "Un titre, une phrase, un bouton et un visuel. Le visiteur doit comprendre l'offre sans faire défiler la page.", "Titre : le résultat obtenu. Phrase : pour qui, et comment."),
            ('Rassurez dès le premier écran', "Des logos de clients ou de partenaires, ou une note d'avis. Uniquement des preuves réelles.", "Une ligne courte qui dit qui vous fait confiance."),
            ('Montrez ce qui vous différencie', "Trois bénéfices, chacun avec son visuel. Le plus important prend toute la largeur.", "Ce que le client y gagne, pas la liste de ce que vous faites."),
            ('Rendez vos points forts évidents', "Quatre blocs courts, faciles à parcourir, avant de parler d'avis ou de prix.", "Un titre de deux ou trois mots, puis une phrase."),
            ('Laissez vos clients convaincre', "Une note, un commentaire, un nom et une photo. Les avis précis comptent plus que les compliments.", "Rien : reprenez les mots exacts de vos clients."),
            ('Répondez aux hésitations', "Les questions que l'on vous pose avant chaque vente : prix, délais, engagement, suite.", "Des réponses directes, en deux ou trois phrases."),
            ('Terminez par une seule action', "La promesse du haut de page, répétée, et le même bouton. Rien d'autre à décider.", "Une question ou une promesse, puis l'action."),
            ('Pied de page', "Mentions légales, politique de confidentialité et contact. Discret, mais obligatoire.", "Vos coordonnées, à jour."),
        ],
        'nav': ['Offre', 'Avis', 'Questions'], 'badge': 'Une preuve courte', 'h1': 'Le résultat que votre client veut obtenir.',
        'sub': "Pour qui, comment, et ce qui rend votre offre différente. Une seule phrase.", 'visual': 'Visuel du produit ou du service',
        'trust': 'Ils nous font confiance', 'client': 'Logo client', 'ben_h': 'Ce que vous y gagnez', 'ben': 'Bénéfice', 'why_h': 'Pourquoi nous choisir', 'why': 'Point fort',
        'rev_h': 'Ce que disent nos clients', 'name': 'Prénom Nom', 'role': 'Métier, ville', 'faq_h': 'Questions fréquentes', 'q': ['Combien ça coûte ?', 'Quels sont les délais ?', 'Suis-je engagé ?', 'Que se passe-t-il ensuite ?'],
        'end': 'Prêt à obtenir ce résultat ?', 'foot': ['Mentions légales', 'Confidentialité', 'Contact'],
        'help_h': 'Vous préférez que nous la construisions pour vous ?', 'help_p': 'Parlons de votre projet en visio, 30 minutes, gratuitement et sans engagement.', 'help_b': 'Réserver un appel',
        'help_u': 'https://msd-media.com/reserver-un-appel/', 'site': 'msd-media.com',
    },
    'en': {
        'title': 'The landing page template', 'lead': 'The 9 sections of a page that converts, in order. On the left, what each one is for and what to write in it.',
        'legend': 'Where a call to action goes', 'write': 'What to write', 'cta': 'Your action', 'more': 'Learn more', 'logo': 'Your logo',
        'notes': [
            ('Navigation bar', 'A logo, two or three links and one button. Every extra link is a way out of the page.', 'The button repeats the main action, in the same words everywhere.'),
            ('Hook visitors right away', 'A headline, a sentence, a button and a visual. Visitors should get the offer without scrolling.', 'Headline: the result they get. Sentence: for whom, and how.'),
            ('Reassure on the first screen', 'Client or partner logos, or a review score. Real proof only.', 'One short line that says who trusts you.'),
            ('Show what sets you apart', 'Three benefits, each with its own visual. The most important one takes the full width.', 'What the client gains, not a list of what you do.'),
            ('Make your strengths obvious', 'Four short blocks, easy to scan, before reviews or pricing.', 'A title of two or three words, then one sentence.'),
            ('Let your clients convince', 'A score, a comment, a name and a photo. Specific reviews matter more than compliments.', 'Nothing: use the exact words of your clients.'),
            ('Answer the hesitations', 'The questions people ask before every sale: price, timing, commitment, next steps.', 'Direct answers, in two or three sentences.'),
            ('End with a single action', 'The promise from the top of the page, repeated, and the same button. Nothing else to decide.', 'A question or a promise, then the action.'),
            ('Footer', 'Legal notice, privacy policy and contact. Discreet, but required.', 'Your contact details, up to date.'),
        ],
        'nav': ['Offer', 'Reviews', 'Questions'], 'badge': 'A short proof', 'h1': 'The result your client wants to get.',
        'sub': 'For whom, how, and what makes your offer different. One sentence only.', 'visual': 'Visual of the product or service',
        'trust': 'They trust us', 'client': 'Client logo', 'ben_h': 'What you gain', 'ben': 'Benefit', 'why_h': 'Why choose us', 'why': 'Strength',
        'rev_h': 'What our clients say', 'name': 'First Last', 'role': 'Job, city', 'faq_h': 'Frequently asked questions', 'q': ['How much does it cost?', 'How long does it take?', 'Am I committed?', 'What happens next?'],
        'end': 'Ready to get this result?', 'foot': ['Legal notice', 'Privacy', 'Contact'],
        'help_h': 'Would you rather have us build it for you?', 'help_p': "Let's talk about your project on a 30-minute video call, free, with no commitment.", 'help_b': 'Book a call',
        'help_u': 'https://msd-media.com/en/book-a-call/', 'site': 'msd-media.com',
    },
}


def dots():
    """Les mains de l'accueil, en tracé vectoriel (même trame, points à 80 % de la cellule)."""
    s = open(os.path.join(ROOT, 'lab', 'home-v2', 'index.html'), encoding='utf-8').read()
    nx, ny, b = re.search(r'id="hands-data">\s*(\d+),(\d+),([^<]+)<', s).groups()
    nx, ny, raw = int(nx), int(ny), base64.b64decode(b.strip())
    d = ''.join(f'M{k % nx} {k // nx}h.8v.8h-.8z' for k in range(nx * ny) if raw[k >> 3] >> (7 - (k & 7)) & 1)
    return f'<svg class="hands" viewBox="0 0 {nx} {ny}" aria-hidden="true"><path fill="#232323" d="{d}"/></svg>'


def lines(*w):
    return '<div class="ln">' + ''.join(f'<i style="width:{x}%"></i>' for x in w) + '</div>'


ICON = '<svg class="pic" viewBox="0 0 48 36" aria-hidden="true"><path d="M2 34 17 14l10 13 6-7 13 14z" fill="#b9b9b9"/><rect x="32" y="4" width="8" height="8" fill="#b9b9b9"/></svg>'


def wire(t):
    btn = f'<span class="b">{t["cta"]}</span>'
    act = lambda n: f'<span class="act"><em>{n}</em>{btn}</span>'
    img = lambda cls, lab='': f'<div class="im {cls}">{ICON}{f"<small>{lab}</small>" if lab else ""}</div>'
    stars = '<div class="st">' + '<svg viewBox="0 0 20 20"><path fill="#232323" d="m10 1 2.8 6 6.2.7-4.600 4.400 1.200 6.400L10 15.400 4.400 18.500l1.200-6.400L1 7.700 7.200 7z"/></svg>' * 5 + '</div>'
    return [
        f'<div class="w nav"><b>{t["logo"]}</b><span class="nl">{"".join(f"<span>{x}</span>" for x in t["nav"])}</span>{act(1)}</div>',
        f'<div class="w hero"><div><span class="bd">{t["badge"]}</span><div class="H1">{t["h1"]}</div><p>{t["sub"]}</p><div class="row">{act(2)}<span class="b o">{t["more"]}</span></div></div>{img("big", t["visual"])}</div>',
        f'<div class="w tr"><span>{t["trust"]}</span>{"".join(f"<i>{t["client"]}</i>" for _ in range(4))}</div>',
        f'<div class="w"><div class="H2">{t["ben_h"]}</div><div class="bg"><div class="c wide"><div><b>{t["ben"]} 1</b>{lines(92, 80, 58)}</div>{img("")}</div>'
        + ''.join(f'<div class="c"><b>{t["ben"]} {n}</b>{lines(94, 70)}{img("")}</div>' for n in (2, 3)) + '</div></div>',
        f'<div class="w"><div class="H2">{t["why_h"]}</div><div class="g4">' + ''.join(f'<div class="c"><span class="n">0{n}</span><b>{t["why"]} {n}</b>{lines(96, 84, 60)}</div>' for n in range(1, 5)) + '</div></div>',
        f'<div class="w"><div class="H2">{t["rev_h"]}</div><div class="g3">' + ''.join(f'<div class="c">{stars}{lines(96, 90, 94, 52)}<div class="who"><u></u><span><b>{t["name"]}</b>{t["role"]}</span></div></div>' for _ in range(3)) + '</div></div>',
        f'<div class="w fq"><div class="H2">{t["faq_h"]}</div><div>' + ''.join(f'<div class="q"><b>{q}</b><span>+</span></div>' for q in t['q']) + '</div></div>',
        f'<div class="w end"><div><div class="H1">{t["end"]}</div>{lines(70, 48)}</div>{act(3)}</div>',
        f'<div class="w ft"><b>{t["logo"]}</b><span class="nl">{"".join(f"<span>{x}</span>" for x in t["foot"])}</span></div>',
    ]


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{width:1240px;background:#efefef;color:#232323;font:400 15px/22px -apple-system,BlinkMacSystemFont,"SF Pro Text",sans-serif;letter-spacing:-.01em}
.top{padding:56px 64px 0}.top img{height:44px;display:block}
.top h1{margin-top:52px;font-size:76px;line-height:78px;font-weight:600;letter-spacing:-.04em}
.lead{display:flex;justify-content:space-between;align-items:flex-end;gap:60px;margin-top:20px}
.lead p{max-width:560px;font-size:19px;line-height:28px;color:#707070}
.lg{display:flex;align-items:center;gap:10px;font-size:14px;white-space:nowrap}
em{display:grid;place-items:center;width:24px;height:24px;background:#232323;color:#fff;font:600 12px/1 -apple-system,sans-serif}
.lg em{width:14px;height:14px}
.hands{display:block;width:1240px;margin:28px 0 36px}
.s{display:grid;grid-template-columns:300px 1fr;gap:44px;padding:0 64px}
.nt{padding:26px 0 34px;border-top:1px solid #232323}
.nt .k{font-size:13px;line-height:18px;color:#707070}
.nt h2{margin:6px 0 10px;font-size:22px;line-height:26px;font-weight:600;letter-spacing:-.03em}
.nt p{font-size:14px;line-height:21px;color:#707070}
.nt .wr{margin-top:12px;color:#232323}.nt .wr b{display:block;font-weight:600}
.w{background:#fff;padding:36px 40px;height:100%}
.w.nav,.w.ft{display:flex;align-items:center;justify-content:space-between}
.nl{display:flex;gap:28px;font-size:14px;color:#707070}
.b{display:inline-block;padding:14px 22px;background:#232323;color:#fff;font-size:14px;line-height:18px;white-space:nowrap}.b.o{background:none;color:#232323;box-shadow:inset 0 0 0 1px #dbdbdb}
.act{position:relative;display:inline-block}.act em{position:absolute;left:-12px;top:-12px;box-shadow:0 0 0 3px #fff}
.row{display:flex;gap:10px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding-top:44px!important;padding-bottom:44px!important}
.bd{display:inline-block;padding:6px 12px;background:#efefef;font-size:13px;line-height:18px}
.H1{margin:18px 0 14px;font-size:42px;line-height:44px;font-weight:600;letter-spacing:-.04em}
.hero p{margin-bottom:26px;font-size:16px;line-height:24px;color:#707070}
.H2{margin-bottom:22px;font-size:28px;line-height:32px;font-weight:600;letter-spacing:-.03em}
.im{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;min-height:130px;background:#e2e2e2;color:#707070}.im.big{min-height:320px;background:#efefef}.im small{font-size:13px}.pic{width:48px}
.tr{display:flex;align-items:center;gap:10px;font-size:14px}.tr>span{flex:1;color:#707070}.tr i{padding:14px 18px;background:#efefef;font-style:normal;font-size:13px;color:#707070}
.c{background:#efefef;padding:22px}.c b{font-weight:600;font-size:17px;line-height:22px}
.ln{display:grid;gap:9px;margin:14px 0 2px}.ln i{height:6px;background:#d2d2d2}
.bg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.wide{grid-column:1/3;display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center}.bg .c .im{margin-top:18px}.bg .wide .im{margin:0;min-height:170px}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.n{display:block;margin-bottom:26px;font-size:13px;color:#707070}
.st{display:flex;gap:3px}.st svg{width:16px}
.who{display:flex;gap:12px;align-items:center;margin-top:24px;font-size:13px;line-height:18px;color:#707070}.who u{width:40px;height:40px;background:#d2d2d2}.who b{display:block;font-size:14px;line-height:18px;color:#232323}
.fq{display:grid;grid-template-columns:240px 1fr;gap:30px}.q{display:flex;justify-content:space-between;padding:16px 18px;background:#efefef;margin-bottom:8px;font-size:15px}.q b{font-weight:600}
.end{background:#232323;color:#fff;display:flex;align-items:center;justify-content:space-between;gap:40px}.end .H1{margin-top:0;font-size:36px;line-height:40px}.end .ln i{background:#4b4b4b}.end .b{background:#fff;color:#232323}.end em{background:#fff;color:#232323;box-shadow:0 0 0 3px #232323}
.help{display:flex;align-items:center;justify-content:space-between;gap:60px;margin-top:56px;padding:56px 64px;background:#fff}
.help h2{font-size:36px;line-height:40px;font-weight:600;letter-spacing:-.03em;max-width:620px}.help p{margin-top:12px;font-size:17px;line-height:26px;color:#707070}
.help a{flex:none;padding:20px 30px;background:#232323;color:#fff;font-size:16px;line-height:20px;text-decoration:none}
.bot{display:flex;justify-content:space-between;padding:24px 64px;font-size:13px;color:#707070}.bot a{color:inherit;text-decoration:none}
"""


def page(lang):
    t = T[lang]
    logo = base64.b64encode(open(os.path.join(ROOT, 'assets/img/logo-black.webp'), 'rb').read()).decode()
    rows = ''.join(
        f'<div class="s"><div class="nt"><div class="k">0{i}</div><h2>{a}</h2><p>{b}</p><p class="wr"><b>{t["write"]}</b>{c}</p></div><div class="wz">{w}</div></div>'
        for i, ((a, b, c), w) in enumerate(zip(t['notes'], wire(t)), 1))
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t['title']} {YEAR} | MSD Media</title><style>{CSS}</style></head><body>
<div class="top"><img src="data:image/webp;base64,{logo}" alt="MSD Media"><h1>{t['title']} {YEAR}</h1>
<div class="lead"><p>{t['lead']}</p><span class="lg"><em></em>{t['legend']}</span></div></div>{dots()}
<main>{rows}</main>
<div class="help"><div><h2>{t['help_h']}</h2><p>{t['help_p']}</p></div><a href="{t['help_u']}">{t['help_b']}</a></div>
<div class="bot"><span>MSD Media</span><a href="https://msd-media.com/">{t['site']}</a></div>
</body></html>"""


JS = """
const { chromium } = require(process.argv[2] + '/node_modules/playwright');
(async () => {
  const D = process.argv[3], b = await chromium.launch({ channel: 'chrome' });
  await Promise.all(['fr', 'en'].map(async l => {
    const p = await b.newPage({ viewport: { width: 1240, height: 1000 }, deviceScaleFactor: 2 });
    await p.goto('file://' + D + '/' + l + '.html');
    const h = await p.evaluate(() => Math.ceil(document.body.getBoundingClientRect().height));
    await p.screenshot({ path: D + '/' + l + '.png', fullPage: true });
    if (l === 'fr') {
      const y = await p.evaluate(() => document.querySelector('main').getBoundingClientRect().top);
      require('fs').writeFileSync(D + '/main.txt', String(y));
      await p.addStyleTag({ content: '.top,.hands,.help,.bot,.nt,em{display:none!important}.s{display:block;padding:0}body{width:1000px;padding:50px 50px 0}' });
      await p.setViewportSize({ width: 1000, height: 1250 });
      await p.screenshot({ path: D + '/structure.png', clip: { x: 0, y: 0, width: 1000, height: 1250 } });
    }
    await p.emulateMedia({ media: 'screen' });
    const q = await b.newPage(); await q.goto('file://' + D + '/' + l + '.html'); await q.emulateMedia({ media: 'screen' });
    await q.pdf({ path: D + '/' + l + '.pdf', width: '1240px', height: (h + 1) + 'px', printBackground: true, pageRanges: '1' });
  }));
  await b.close();
})();
"""


def main():
    from PIL import Image, ImageFilter
    with tempfile.TemporaryDirectory() as d:
        for l in T:
            open(os.path.join(d, l + '.html'), 'w', encoding='utf-8').write(page(l))
        open(os.path.join(d, 'r.cjs'), 'w').write(JS)
        subprocess.run(['node', os.path.join(d, 'r.cjs'), ROOT, d], check=True, timeout=90)
        for l in T:
            data = open(os.path.join(d, l + '.pdf'), 'rb').read()
            open(os.path.join(ROOT, 'assets', 'downloads', f'template-landing-page-{YEAR}-{l}.pdf'), 'wb').write(data)
        im = Image.open(os.path.join(d, 'fr.png')).convert('RGB')
        k = 1000 / im.width
        top = int(float(open(os.path.join(d, 'main.txt')).read()) * 2 * k)
        im = im.resize((1000, round(im.height * k)), Image.LANCZOS)
        flou = im.filter(ImageFilter.GaussianBlur(9))
        flou.paste(im.crop((0, 0, 1000, top - 4)), (0, 0))  # le titre reste net, les 9 sections sont floues
        flou.save(os.path.join(ROOT, 'assets/img', f'template-landing-page-{YEAR}-flou.webp'), quality=80, method=6)
        st = Image.open(os.path.join(d, 'structure.png')).convert('RGB')
        assert st.size == (2000, 2500), st.size
        st.resize((1000, 1250), Image.LANCZOS).save(os.path.join(ROOT, 'assets/img', f'template-landing-page-{YEAR}-structure.webp'), quality=84, method=6)
        print('aperçu', im.size, 'structure', (1000, 1250))
        im.save('/private/tmp/claude-501/s/335490661632/scratchpad/tpl/fr-net.png') if os.path.isdir('/private/tmp/claude-501/s/335490661632/scratchpad/tpl') else None


if __name__ == '__main__':
    main()
