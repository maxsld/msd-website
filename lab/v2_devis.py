"""Page /devis/ (V2) : formulaire de demande de devis en 4 étapes, sans IA.

Envoi vers le dashboard (app.msd-media.com/api/quote-requests) : la demande est enregistrée, Maxens reçoit
Telegram + e-mail, le prospect reçoit une confirmation. Une routine Claude prépare ensuite le devis
(statut « Formulaire site ») que Maxens vérifie avant envoi.
"""

TITLE = 'Demande de devis : site web ou landing page, réponse sous 24 h'
DESCRIPTION = ('Décrivez votre projet en 2 minutes : landing page, site vitrine, refonte, application web ou SEO. '
               'Devis détaillé envoyé sous 24 h, sans engagement.')

SECTORS = ['Médecine esthétique', 'Médecin ou cabinet médical', 'Dentiste', 'Avocat', 'Immobilier', 'Restaurant',
           'Artisan', 'Architecte', 'Startup', 'Commerce', 'Formation', 'Autre']


def chips(name, options, multi=False, required=False):
    kind = 'checkbox' if multi else 'radio'
    req = ' data-required' if required else ''
    return (f'<div class="qchips" role="{"group" if multi else "radiogroup"}" data-name="{name}"{req}>' + ''.join(
        f'<label class="qchip"><input type="{kind}" name="{name}" value="{v}"><span>{t}</span></label>' for v, t in options) + '</div>')


def q(label, body, cond=None, hint=None, cls=''):
    c = f' data-if="{cond}"' if cond else ''
    h = f'<p class="qhint">{hint}</p>' if hint else ''
    return f'<div class="qrow {cls}"{c}><div class="qlabel">{label}</div>{h}{body}</div>'


def page():
    projects = [('landing', 'Landing page', 'Une page pour une offre, un produit ou une campagne'),
                ('vitrine', 'Site vitrine', 'Présenter votre activité, plusieurs pages'),
                ('refonte', 'Refonte', 'Refaire un site qui existe déjà'),
                ('app', 'Application web', 'Espace client, outil, plateforme'),
                ('seo', 'SEO et visibilité', 'Être trouvé sur Google et Maps'),
                ('unsure', 'Pas encore sûr', 'On en parle et je vous oriente')]
    tiles = '<div class="qtiles" role="radiogroup" data-name="project" data-required>' + ''.join(
        f'<label class="qtile"><input type="radio" name="project" value="{v}"><span class="qtile__t">{t}</span><span class="qtile__d">{d}</span></label>'
        for v, t, d in projects) + '</div>'
    sectors = ''.join(f'<option>{s}</option>' for s in SECTORS)
    step1 = (q('Quel est votre projet ?', tiles)
             + q('Votre activité', f'<input class="qinput" name="sector" list="qsectors" maxlength="80" placeholder="Ex. cabinet de médecine esthétique, restaurant, startup" autocomplete="off"><datalist id="qsectors">{sectors}</datalist>'))
    step2 = (q('Combien de pages environ ?', chips('pages', [('1', 'Une page'), ('2-5', '2 à 5'), ('6-10', '6 à 10'), ('10+', 'Plus de 10'), ('unknown', 'Je ne sais pas')]), cond='vitrine refonte app unsure')
             + q('Adresse du site actuel', '<input class="qinput" name="current_site" type="url" inputmode="url" maxlength="200" placeholder="https://" data-required>', cond='refonte seo')
             + q('Avez-vous déjà un site ?', '<input class="qinput" name="current_site_opt" type="url" inputmode="url" maxlength="200" placeholder="https:// (facultatif)">', cond='landing vitrine app unsure')
             + q('Ce que le site doit permettre', chips('features', [('rdv', 'Prise de rendez-vous'), ('formulaire', 'Formulaire de contact'), ('paiement', 'Paiement en ligne'), ('catalogue', 'Catalogue ou produits'), ('blog', 'Blog'), ('multilingue', 'Plusieurs langues'), ('espace', 'Espace client')], multi=True), cond='landing vitrine refonte app unsure', hint='Plusieurs choix possibles.')
             + q('Outils à brancher', '<input class="qinput" name="tools" maxlength="200" placeholder="Ex. Doctolib, Calendly, Stripe, Shopify (facultatif)">', cond='landing vitrine refonte app unsure')
             + q('Les textes', chips('content', [('ready', 'Ils sont prêts'), ('partial', 'En partie'), ('delegate', 'À rédiger par MSD Media')]), cond='landing vitrine refonte app unsure')
             + q('Logo et photos', chips('visuals', [('ready', 'Prêts'), ('partial', 'Logo seulement'), ('none', 'Rien pour l\'instant')]), cond='landing vitrine refonte app unsure'))
    step3 = (q('Votre objectif principal', chips('goal', [('rdv', 'Plus de rendez-vous'), ('leads', 'Plus de demandes'), ('vente', 'Vendre en ligne'), ('lancement', 'Lancer une offre'), ('credibilite', 'Être plus crédible'), ('visibilite', 'Être trouvé sur Google')], required=True))
             + q('Pour quand ?', chips('deadline', [('asap', 'Dès que possible'), ('1m', 'Dans le mois'), ('3m', 'D\'ici 3 mois'), ('flexible', 'Pas de date précise')], required=True))
             + q('Votre budget', chips('budget', [('lt2', 'Moins de 2 000 €'), ('2-5', '2 000 à 5 000 €'), ('5-10', '5 000 à 10 000 €'), ('10+', 'Plus de 10 000 €'), ('unknown', 'Je ne sais pas encore')], required=True), hint='Pour vous proposer la bonne formule. Hors taxes.')
             + q('Autre chose à savoir ?', '<textarea class="qinput qtext" name="message" maxlength="2000" rows="4" placeholder="Un exemple de site que vous aimez, une contrainte, une date importante (facultatif)"></textarea>'))
    step4 = ('<div class="qgrid">'
             + q('Prénom', '<input class="qinput" name="first_name" maxlength="60" autocomplete="given-name" data-required>')
             + q('Nom', '<input class="qinput" name="last_name" maxlength="60" autocomplete="family-name">')
             + q('Entreprise', '<input class="qinput" name="company" maxlength="120" autocomplete="organization">')
             + q('Téléphone', '<input class="qinput" name="phone" type="tel" maxlength="30" autocomplete="tel" placeholder="Facultatif">')
             + '</div>'
             + q('E-mail', '<input class="qinput" name="email" type="email" maxlength="200" autocomplete="email" data-required>', hint='Le devis vous sera envoyé à cette adresse.')
             + '<label class="qconsent"><input type="checkbox" name="consent" data-required><span>J\'accepte que MSD Media utilise ces informations pour préparer mon devis et me recontacter. Elles ne sont ni revendues ni utilisées pour autre chose. <a href="/terms/politique-confidentialite.html">Confidentialité</a></span></label>'
             + '<input class="qhp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
             + '<div class="qcaptcha" data-turnstile></div>')
    steps = [('Votre projet', step1), ('Le contenu', step2), ('Objectif et délai', step3), ('Vos coordonnées', step4)]
    fs = ''.join(f'<fieldset class="qstep" data-step="{i + 1}"{"" if i == 0 else " hidden"}><legend class="qstep__title"><span class="qstep__n">Étape {i + 1} sur 4</span>{t}</legend>{body}</fieldset>'
                 for i, (t, body) in enumerate(steps))
    hero_ = f"""<section class="bhero">
    <div class="wrap">
      <div class="bhero__top">
        <div><div class="bhero__kicker">Demande de devis</div><h1 class="h1">Votre devis en 2 minutes.</h1><p class="bhero__lead">Quelques questions sur votre projet. Je prépare un devis détaillé et vous l'envoie sous 24 h, sans engagement.</p></div>
        <div class="bhero__count"><b>24 h</b>pour recevoir votre devis</div>
      </div>
    </div>
  </section>"""
    form_ = f"""<section class="sec" id="formulaire" style="padding-top: 8px">
    <div class="wrap qwrap">
      <form class="qform" novalidate data-quote>
        <div class="qbar" aria-hidden="true"><span style="width: 25%"></span></div>
        {fs}
        <p class="qerror" role="alert" hidden></p>
        <div class="qnav">
          <button class="btn btn--outline btn--sm" type="button" data-prev hidden>Retour</button>
          <button class="btn btn--dark" type="button" data-next>Continuer <span aria-hidden="true">→</span></button>
          <button class="btn btn--dark" type="submit" data-submit hidden>Recevoir mon devis <span aria-hidden="true">→</span></button>
        </div>
        <div class="qdone" hidden><div class="qdone__mark" aria-hidden="true">✓</div><h2 class="h2">Merci<span data-done-name></span>.</h2><p class="t17 muted">Votre demande est bien reçue. Je prépare votre devis et vous l'envoie sous 24 h. Un e-mail de confirmation vient de partir à <b data-done-email></b>.</p><a class="btn btn--outline btn--sm" href="/realisations/">Voir nos réalisations en attendant</a></div>
      </form>
      <aside class="qaside">
        <div class="qaside__title">Comment ça se passe</div>
        <ol class="qsteps"><li><b>Vous décrivez votre projet</b><span>Quatre étapes, environ 2 minutes.</span></li><li><b>Je prépare votre devis</b><span>Prestations, délais et prix détaillés, ligne par ligne.</span></li><li><b>Vous le recevez sous 24 h</b><span>Par e-mail, sans engagement.</span></li></ol>
        <p class="qaside__alt">Vous préférez en parler ? <a href="/reserver-un-appel/">Réserver un appel</a></p>
      </aside>
    </div>
  </section>"""
    return [hero_, form_, JS]


JS = r"""<script>
(function () {
  var form = document.querySelector('[data-quote]'); if (!form) return;
  var local = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  var API = local ? 'http://localhost:3200/api/quote-requests' : 'https://app.msd-media.com/api/quote-requests';
  var SITEKEY = '0x4AAAAAACzTY9vZj2kS5nhl';
  var steps = form.querySelectorAll('.qstep'), bar = form.querySelector('.qbar span'), err = form.querySelector('.qerror');
  var prev = form.querySelector('[data-prev]'), next = form.querySelector('[data-next]'), submit = form.querySelector('[data-submit]');
  var cur = 0, tsWidget = null;
  function val(name) { var el = form.querySelector('[name="' + name + '"]:checked') || form.querySelector('[name="' + name + '"]:not([type=radio]):not([type=checkbox])'); return el ? el.value.trim() : ''; }
  function vals(name) { return Array.prototype.map.call(form.querySelectorAll('[name="' + name + '"]:checked'), function (e) { return e.value; }); }
  function project() { return val('project'); }
  function visible(el) { var c = el.getAttribute('data-if'); return !c || c.split(' ').indexOf(project()) > -1; }
  function applyIf() { form.querySelectorAll('[data-if]').forEach(function (el) { el.hidden = !visible(el); }); }
  function show(i) {
    cur = i; steps.forEach(function (s, k) { s.hidden = k !== i; });
    bar.style.width = ((i + 1) / steps.length * 100) + '%';
    prev.hidden = i === 0; next.hidden = i === steps.length - 1; submit.hidden = i !== steps.length - 1;
    err.hidden = true; applyIf();
    if (i === steps.length - 1) loadTurnstile();
    var top = form.getBoundingClientRect().top + window.scrollY - 120; if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'smooth' });
  }
  function check(i) {
    var bad = null;
    steps[i].querySelectorAll('[data-required]').forEach(function (el) {
      if (bad) return; var row = el.closest('.qrow'); if (row && row.hidden) return;
      var ok = el.matches('.qchips, .qtiles') ? !!el.querySelector('input:checked') : el.type === 'checkbox' ? el.checked : el.value.trim() !== '';
      if (ok && el.type === 'email') ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim());
      if (ok && el.type === 'url') ok = /^(https?:\/\/)?[^\s.]+\.[^\s]{2,}$/i.test(el.value.trim());
      if (!ok) bad = el;
    });
    if (bad) {
      var label = bad.closest('.qrow') ? bad.closest('.qrow').querySelector('.qlabel').textContent : 'Le consentement';
      err.textContent = bad.type === 'email' && bad.value ? 'Cette adresse e-mail ne semble pas valide.' : bad.type === 'checkbox' ? 'Merci de cocher la case de consentement pour envoyer la demande.' : 'À compléter : ' + label.toLowerCase().replace(/ \?$/, '') + '.';
      err.hidden = false; (bad.matches('.qchips, .qtiles') ? bad.querySelector('input') : bad).focus(); return false;
    }
    return true;
  }
  function loadTurnstile() {
    if (local || tsWidget !== null) return; tsWidget = false;
    var s = document.createElement('script'); s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'; s.async = true;
    s.onload = function () { tsWidget = window.turnstile.render(form.querySelector('[data-turnstile]'), { sitekey: SITEKEY, size: 'flexible' }); };
    document.head.appendChild(s);
  }
  form.addEventListener('change', function (e) { if (e.target.name === 'project') applyIf(); if (e.target.type === 'radio' || e.target.type === 'checkbox') err.hidden = true; });
  form.addEventListener('input', function (e) { if (e.target.type !== 'radio' && e.target.type !== 'checkbox') err.hidden = true; });
  form.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < steps.length - 1) { e.preventDefault(); next.click(); } });
  next.addEventListener('click', function () { if (check(cur)) show(cur + 1); });
  prev.addEventListener('click', function () { show(cur - 1); });
  form.addEventListener('submit', function (e) {
    e.preventDefault(); if (!check(cur)) return;
    var p = project(), url = val('current_site') || val('current_site_opt');
    if (url && !/^https?:\/\//i.test(url)) url = 'https://' + url;
    var tokenEl = form.querySelector('[name="cf-turnstile-response"]');
    if (!local && (!tokenEl || !tokenEl.value)) { err.textContent = 'Vérification anti-robot en cours, réessayez dans un instant.'; err.hidden = false; return; }
    var data = {
      project: p, sector: val('sector') || undefined,
      pages: visibleName('pages') ? val('pages') || undefined : undefined,
      current_site: url || undefined,
      features: visibleName('features') ? vals('features') : undefined,
      tools: visibleName('tools') ? val('tools') || undefined : undefined,
      content: visibleName('content') ? val('content') || undefined : undefined,
      visuals: visibleName('visuals') ? val('visuals') || undefined : undefined,
      goal: val('goal'), deadline: val('deadline'), budget: val('budget'),
      message: val('message') || undefined,
      first_name: val('first_name'), last_name: val('last_name') || undefined, company: val('company') || undefined,
      email: val('email'), phone: val('phone') || undefined,
      page: document.referrer && document.referrer.indexOf(location.host) > -1 ? new URL(document.referrer).pathname : location.pathname,
      consent: true, website: form.querySelector('[name="website"]').value,
      cf_turnstile_token: tokenEl ? tokenEl.value : undefined
    };
    submit.disabled = true; submit.firstChild.textContent = 'Envoi en cours ';
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw new Error(j.error || 'Envoi impossible.'); }); })
      .then(function () {
        form.querySelectorAll('.qstep, .qnav, .qbar, .qerror').forEach(function (el) { el.hidden = true; });
        form.querySelector('[data-done-name]').textContent = ', ' + data.first_name;
        form.querySelector('[data-done-email]').textContent = data.email;
        form.querySelector('.qdone').hidden = false;
        if (window.gtag) window.gtag('event', 'generate_lead', { form: 'devis', project: p });
      })
      .catch(function (x) {
        err.textContent = (x && x.message ? x.message : 'Envoi impossible.') + ' Vous pouvez aussi écrire à maxens.soldan@msd-media.com.';
        err.hidden = false; submit.disabled = false; submit.firstChild.textContent = 'Recevoir mon devis ';
        if (window.turnstile && tsWidget) window.turnstile.reset(tsWidget);
      });
  });
  function visibleName(name) { var el = form.querySelector('[name="' + name + '"]'); var row = el && el.closest('.qrow'); return row && visible(row); }
  show(0);
})();
</script>"""

CSS = r"""
/* ---- formulaire de devis ---- */
.qwrap { display: grid; grid-template-columns: minmax(0, 1fr) 320px; gap: 48px; align-items: start; }
.qform { background: var(--card); padding: 40px; position: relative; }
.qbar { height: 2px; background: var(--divider); margin: -40px -40px 36px; }
.qbar span { display: block; height: 100%; background: var(--fg); transition: width .35s ease; }
.qstep { border: 0; margin: 0; padding: 0; min-width: 0; }
.qstep[hidden], .qrow[hidden], .qdone[hidden], .qerror[hidden], [data-prev][hidden], [data-next][hidden], [data-submit][hidden], .qnav[hidden], .qbar[hidden] { display: none; }
.qstep__title { padding: 0; margin-bottom: 28px; font-size: 28px; line-height: 32px; font-weight: 600; letter-spacing: -0.03em; }
.qstep__n { display: block; margin-bottom: 10px; font-size: 13px; line-height: 18px; font-weight: 400; letter-spacing: 0; color: var(--muted); }
.qrow { margin-bottom: 28px; }
.qlabel { font-size: 15px; line-height: 20px; font-weight: 600; margin-bottom: 12px; }
.qhint { margin: -6px 0 12px; font-size: 13px; line-height: 18px; color: var(--muted); }
.qtiles { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
.qtile { position: relative; display: flex; flex-direction: column; gap: 6px; padding: 18px; background: var(--bg); cursor: pointer; box-shadow: inset 0 0 0 1px transparent; transition: box-shadow .15s ease, background .15s ease; }
.qtile:hover { box-shadow: inset 0 0 0 1px var(--divider); }
.qtile__t { font-size: 15px; line-height: 20px; font-weight: 600; }
.qtile__d { font-size: 13px; line-height: 18px; color: var(--muted); }
.qtile:has(input:checked) { background: var(--fg); color: #fff; }
.qtile:has(input:checked) .qtile__d { color: rgba(255, 255, 255, .65); }
.qtile input, .qchip input { position: absolute; opacity: 0; pointer-events: none; }
.qtile:has(input:focus-visible), .qchip:has(input:focus-visible) { outline: 2px solid var(--fg); outline-offset: 2px; }
.qchips { display: flex; flex-wrap: wrap; gap: 8px; }
.qchip { position: relative; cursor: pointer; }
.qchip span { display: inline-block; padding: 11px 16px; font-size: 14px; line-height: 18px; background: var(--bg); box-shadow: inset 0 0 0 1px transparent; transition: background .15s ease, box-shadow .15s ease; }
.qchip:hover span { box-shadow: inset 0 0 0 1px var(--divider); }
.qchip input:checked + span { background: var(--fg); color: #fff; }
.qinput { display: block; width: 100%; padding: 15px 16px; border: 0; background: var(--bg); font: inherit; font-size: 15px; color: var(--fg); box-shadow: inset 0 0 0 1px transparent; outline: 0; border-radius: 0; }
.qinput:focus { box-shadow: inset 0 0 0 1px var(--fg); background: var(--card); }
.qinput::placeholder { color: #9a9a9a; }
.qtext { resize: vertical; min-height: 110px; line-height: 22px; }
.qgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 0 16px; }
.qconsent { display: flex; gap: 12px; align-items: flex-start; font-size: 13px; line-height: 19px; color: var(--muted); margin: 4px 0 20px; cursor: pointer; }
.qconsent input { flex: none; width: 18px; height: 18px; margin: 1px 0 0; accent-color: var(--fg); }
.qconsent a { color: var(--fg); text-decoration: underline; }
.qhp { position: absolute; left: -9999px; width: 1px; height: 1px; opacity: 0; }
.qcaptcha:empty { display: none; }
.qcaptcha { margin-bottom: 20px; }
.qerror { margin: 0 0 20px; padding: 12px 16px; background: #fdf1f1; color: #9b2c2c; font-size: 14px; line-height: 20px; }
.qnav { display: flex; justify-content: space-between; gap: 12px; padding-top: 8px; border-top: 1px solid var(--divider); padding-top: 24px; }
.qnav [data-next], .qnav [data-submit] { margin-left: auto; }
.qnav button:disabled { opacity: .6; cursor: progress; }
.qdone { padding: 24px 0 8px; }
.qdone__mark { display: grid; place-items: center; width: 48px; height: 48px; margin-bottom: 24px; background: var(--fg); color: #fff; font-size: 22px; }
.qdone .t17 { max-width: 520px; margin: 12px 0 28px; }
.qaside { position: sticky; top: 110px; padding-top: 8px; }
.qaside__title { font-size: 13px; line-height: 18px; color: var(--muted); padding-bottom: 14px; border-bottom: 1px solid var(--fg); }
.qsteps { list-style: none; margin: 0; padding: 0; counter-reset: q; }
.qsteps li { counter-increment: q; display: grid; grid-template-columns: 36px minmax(0, 1fr); padding: 18px 0; border-bottom: 1px solid var(--divider); font-size: 14px; line-height: 20px; }
.qsteps li::before { content: "0" counter(q); grid-row: span 2; color: var(--muted); font-size: 13px; }
.qsteps b { font-weight: 600; }
.qsteps span { color: var(--muted); }
.qaside__alt { margin: 20px 0 0; font-size: 14px; line-height: 20px; color: var(--muted); }
.qaside__alt a { color: var(--fg); text-decoration: underline; }
@media (max-width: 960px) {
  .qwrap { grid-template-columns: minmax(0, 1fr); gap: 32px; }
  .qaside { position: static; }
}
@media (max-width: 600px) {
  .qform { padding: 28px 20px; }
  .qbar { margin: -28px -20px 28px; }
  .qtiles { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
  .qtile { padding: 14px; }
  .qgrid { grid-template-columns: minmax(0, 1fr); }
  .qstep__title { font-size: 24px; line-height: 28px; }
  .qnav .btn { padding-left: 18px; padding-right: 18px; }
}
"""
