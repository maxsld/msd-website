/**
 * seo-pilot-data.mjs
 *
 * Relevé Search Console pour le pilote SEO hebdomadaire (.github/workflows/seo-pilot.yml).
 * Compare les 28 derniers jours disponibles aux 28 jours précédents et écrit :
 *   - seo-pilot/data/<date>.json : les données brutes, gardées pour l'historique ;
 *   - seo-pilot/data/latest.md   : la synthèse que lit le pilote.
 *
 * Variables : GOOGLE_SERVICE_ACCOUNT_EMAIL, GOOGLE_SERVICE_ACCOUNT_PRIVATE_KEY, GSC_SITE_URL
 * (lues dans l'environnement, ou dans .env.analytics en local).
 */
import fs from 'node:fs';
import path from 'node:path';
import { JWT } from 'google-auth-library';

if (fs.existsSync('.env.analytics')) {
  for (const line of fs.readFileSync('.env.analytics', 'utf8').split(/\r?\n/)) {
    const eq = line.indexOf('=');
    if (eq === -1 || line.trim().startsWith('#')) continue;
    const key = line.slice(0, eq).trim();
    let value = line.slice(eq + 1).trim();
    if (/^(["']).*\1$/.test(value)) value = value.slice(1, -1);
    process.env[key] ??= value;
  }
}

const SITE = 'https://msd-media.com';
const DAY = 86400000;
// Search Console a environ 3 jours de retard : on s'arrête avant pour ne pas lire des jours incomplets.
const end = new Date(Date.now() - 3 * DAY);
const iso = (d) => d.toISOString().slice(0, 10);
const periods = {
  current: { startDate: iso(new Date(end - 27 * DAY)), endDate: iso(end) },
  previous: { startDate: iso(new Date(end - 55 * DAY)), endDate: iso(new Date(end - 28 * DAY)) },
};

const client = new JWT({
  email: process.env.GOOGLE_SERVICE_ACCOUNT_EMAIL,
  key: process.env.GOOGLE_SERVICE_ACCOUNT_PRIVATE_KEY.replace(/\\n/g, '\n'),
  scopes: ['https://www.googleapis.com/auth/webmasters.readonly', 'https://www.googleapis.com/auth/analytics.readonly'],
});
const { token } = await client.getAccessToken();

async function query(period, dimensions) {
  const url = `https://searchconsole.googleapis.com/webmasters/v3/sites/${encodeURIComponent(process.env.GSC_SITE_URL)}/searchAnalytics/query`;
  const res = await fetch(url, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ ...period, dimensions, rowLimit: 5000 }),
  });
  if (!res.ok) throw new Error(`Search Console ${res.status}: ${(await res.text()).slice(0, 300)}`);
  // Les ancres (#section) dupliquent la page : on les regroupe sur l'URL de la page.
  const rows = new Map();
  for (const r of (await res.json()).rows || []) {
    const keys = r.keys.map((k) => k.replace(SITE, '').replace(/#.*$/, '') || '/');
    const id = keys.join(' | ');
    const prev = rows.get(id);
    if (!prev || r.impressions > prev.impressions) rows.set(id, { keys, clicks: r.clicks, impressions: r.impressions, ctr: r.ctr, position: r.position });
  }
  return [...rows.values()];
}

const data = { generatedAt: new Date().toISOString(), periods };
for (const [name, period] of Object.entries(periods)) {
  data[name] = { pages: await query(period, ['page']), queries: await query(period, ['page', 'query']) };
}

// GA4 : visites et demandes venues de Google. Un lead = formulaire confirmé
// (lead_confirmed) ou rendez-vous confirmé (booking_completed) ; une intention =
// clic vers la prise de rendez-vous ou tentative d'envoi du formulaire.
// GA4 ne voit que les visiteurs qui acceptent les cookies : les chiffres sont des minimums.
const LEAD_EVENTS = ['lead_confirmed', 'booking_completed'];
const INTENT_EVENTS = ['booking_intent', 'form_submit_attempt'];
async function ga4(period, body) {
  const res = await fetch(`https://analyticsdata.googleapis.com/v1beta/properties/${process.env.GA4_PROPERTY_ID}:runReport`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ dateRanges: [period], ...body }),
  });
  if (!res.ok) throw new Error(`GA4 ${res.status}: ${(await res.text()).slice(0, 300)}`);
  return ((await res.json()).rows || []).map((r) => ({ keys: r.dimensionValues.map((d) => d.value), value: Number(r.metricValues[0].value) }));
}
const organic = { filter: { fieldName: 'sessionDefaultChannelGroup', stringFilter: { value: 'Organic Search' } } };
const eventsIn = (names) => ({ filter: { fieldName: 'eventName', inListFilter: { values: names } } });
if (process.env.GA4_PROPERTY_ID) {
  for (const [name, period] of Object.entries(periods)) {
    try {
      data[name].ga4 = {
        sessions: await ga4(period, { dimensions: [{ name: 'sessionDefaultChannelGroup' }], metrics: [{ name: 'sessions' }] }),
        events: await ga4(period, { dimensions: [{ name: 'eventName' }, { name: 'sessionDefaultChannelGroup' }], metrics: [{ name: 'eventCount' }], dimensionFilter: eventsIn([...LEAD_EVENTS, ...INTENT_EVENTS]) }),
        landing: await ga4(period, { dimensions: [{ name: 'landingPage' }], metrics: [{ name: 'sessions' }], dimensionFilter: organic, limit: 20 }),
        leadPages: await ga4(period, { dimensions: [{ name: 'landingPage' }, { name: 'eventName' }], metrics: [{ name: 'eventCount' }], dimensionFilter: { andGroup: { expressions: [organic, eventsIn([...LEAD_EVENTS, ...INTENT_EVENTS])] } } }),
        // Par source et support, pour isoler les IA (chatgpt.com, perplexity.ai…) et LinkedIn,
        // que le regroupement par défaut de GA4 noie dans « Referral » et « Organic Social ».
        sources: await ga4(period, { dimensions: [{ name: 'sessionSource' }, { name: 'sessionMedium' }], metrics: [{ name: 'sessions' }] }),
        sourceEvents: await ga4(period, { dimensions: [{ name: 'sessionSource' }, { name: 'sessionMedium' }, { name: 'eventName' }], metrics: [{ name: 'eventCount' }], dimensionFilter: eventsIn([...LEAD_EVENTS, ...INTENT_EVENTS]) }),
      };
    } catch (e) {
      console.warn(`GA4 indisponible (${name}) : ${e.message}`);
    }
  }
}

// Tests avant / après : clics et impressions par page et par jour sur 120 jours, pour mesurer
// chaque changement du journal face au reste du site (le témoin), qui absorbe saisonnalité et mises à jour Google.
async function dailyPages() {
  const url = `https://searchconsole.googleapis.com/webmasters/v3/sites/${encodeURIComponent(process.env.GSC_SITE_URL)}/searchAnalytics/query`;
  const rows = [];
  for (let startRow = 0; ; startRow += 25000) {
    const res = await fetch(url, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ startDate: iso(new Date(end - 119 * DAY)), endDate: iso(end), dimensions: ['page', 'date'], rowLimit: 25000, startRow }),
    });
    if (!res.ok) throw new Error(`Search Console ${res.status}: ${(await res.text()).slice(0, 300)}`);
    const batch = (await res.json()).rows || [];
    rows.push(...batch);
    if (batch.length < 25000) break;
  }
  // Les ancres (#section) s'additionnent sur la page.
  const daily = new Map();
  for (const r of rows) {
    const id = `${r.keys[0].replace(SITE, '').replace(/#.*$/, '') || '/'}|${r.keys[1]}`;
    const d = daily.get(id) || { page: id.split('|')[0], date: r.keys[1], clicks: 0, impressions: 0, posSum: 0 };
    d.clicks += r.clicks; d.impressions += r.impressions; d.posSum += r.position * r.impressions;
    daily.set(id, d);
  }
  return [...daily.values()];
}
// Pas gardé dans l'historique JSON : trop volumineux, et recalculable.
const daily = await dailyPages();

const dir = path.join('seo-pilot', 'data');
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, `${iso(new Date())}.json`), JSON.stringify(data));

// Synthèse lisible : pages, évolution, et requêtes où un gain est à portée.
const prevPages = new Map(data.previous.pages.map((r) => [r.keys[0], r]));
const fmt = (n, d = 1) => Number(n).toFixed(d);
const sum = (rows, k) => rows.reduce((s, r) => s + r[k], 0);
const nonBrand = (rows) => rows.filter((r) => !/msd|maxens|soldan/i.test(r.keys[1]));
// Visibilité globale : combien de requêtes font apparaître le site, et à quelle hauteur
// (meilleure position du site sur chaque requête).
function visibility(name) {
  const best = new Map();
  for (const r of data[name].queries) if (!best.has(r.keys[1]) || r.position < best.get(r.keys[1])) best.set(r.keys[1], r.position);
  const pages = data[name].pages, impressions = sum(pages, 'impressions'), clicks = sum(pages, 'clicks');
  const positions = [...best.values()];
  return {
    impressions, clicks,
    ctr: impressions ? (clicks / impressions) * 100 : 0,
    position: impressions ? pages.reduce((s, r) => s + r.position * r.impressions, 0) / impressions : 0,
    queries: best.size, top10: positions.filter((p) => p <= 10).length, top3: positions.filter((p) => p <= 3).length, pages: pages.length,
  };
}
function visibilityRows() {
  const c = visibility('current'), p = visibility('previous');
  return [
    ['Impressions', c.impressions, p.impressions], ['Clics', c.clicks, p.clicks],
    ['Taux de clic', `${fmt(c.ctr, 2)} %`, `${fmt(p.ctr, 2)} %`], ['Position moyenne', fmt(c.position), fmt(p.position)],
    ['Requêtes où le site apparaît', c.queries, p.queries], ['Requêtes en top 10', c.top10, p.top10],
    ['Requêtes en top 3', c.top3, p.top3], ['Pages vues dans Google', c.pages, p.pages],
  ].map(([k, a, b]) => `| ${k} | ${a} | ${b} |`);
}
const lines = [
  `# Relevé Search Console du ${iso(new Date())}`,
  '',
  `Période : ${periods.current.startDate} → ${periods.current.endDate}, comparée à ${periods.previous.startDate} → ${periods.previous.endDate}.`,
  '',
  `Total : ${sum(data.current.pages, 'clicks')} clics (avant : ${sum(data.previous.pages, 'clicks')}), ${sum(data.current.pages, 'impressions')} impressions (avant : ${sum(data.previous.pages, 'impressions')}).`,
  '',
  // L'indicateur de la stratégie : les clics sur des recherches qui ne contiennent pas le nom de la marque.
  `Clics hors marque : ${sum(nonBrand(data.current.queries), 'clicks')} (avant : ${sum(nonBrand(data.previous.queries), 'clicks')}), sur ${sum(nonBrand(data.current.queries), 'impressions')} impressions (avant : ${sum(nonBrand(data.previous.queries), 'impressions')}).`,
  '',
  '## Visibilité Google',
  '',
  '| Indicateur | Maintenant | Avant |',
  '|---|---|---|',
  ...visibilityRows(),
  '',
  '## Pages (top 40 par impressions)',
  '',
  '| Page | Impr. | Δ impr. | Clics | Δ clics | CTR | Position | Δ position |',
  '|---|---|---|---|---|---|---|---|',
];
for (const r of [...data.current.pages].sort((a, b) => b.impressions - a.impressions).slice(0, 40)) {
  const p = prevPages.get(r.keys[0]);
  lines.push(`| ${r.keys[0]} | ${r.impressions} | ${p ? r.impressions - p.impressions : 'nouveau'} | ${r.clicks} | ${p ? r.clicks - p.clicks : '-'} | ${fmt(r.ctr * 100)} % | ${fmt(r.position)} | ${p ? fmt(p.position - r.position) : '-'} |`);
}
lines.push('', '_Δ position positif = la page est montée._', '', '## Requêtes à portée (position 4 à 20, au moins 15 impressions)', '', '| Requête | Page | Impr. | Clics | CTR | Position |', '|---|---|---|---|---|---|');
for (const r of data.current.queries.filter((q) => q.position >= 4 && q.position <= 20 && q.impressions >= 15).sort((a, b) => b.impressions - a.impressions).slice(0, 40)) {
  lines.push(`| ${r.keys[1]} | ${r.keys[0]} | ${r.impressions} | ${r.clicks} | ${fmt(r.ctr * 100)} % | ${fmt(r.position)} |`);
}
lines.push('', '## Pages en baisse (au moins 30 impressions avant, −25 % ou −3 places)', '');
const drops = data.current.pages.map((r) => [r, prevPages.get(r.keys[0])]).filter(([r, p]) => p && p.impressions >= 30 && (r.impressions < p.impressions * 0.75 || r.position - p.position >= 3));
lines.push(drops.length ? drops.map(([r, p]) => `- ${r.keys[0]} : ${p.impressions} → ${r.impressions} impressions, position ${fmt(p.position)} → ${fmt(r.position)}`).join('\n') : 'Aucune.');
const g = (name) => data[name].ga4;
if (g('current')) {
  const count = (name, events, channel = 'Organic Search') => (g(name)?.events || []).filter((r) => events.includes(r.keys[0]) && r.keys[1] === channel).reduce((s, r) => s + r.value, 0);
  const sessions = (name) => (g(name)?.sessions || []).find((r) => r.keys[0] === 'Organic Search')?.value || 0;
  lines.push('', '## Conversions venues de Google (GA4, 28 jours)', '',
    `- Visites depuis Google : ${sessions('current')} (avant : ${sessions('previous')}).`,
    `- **Leads** (formulaire ou rendez-vous confirmés) : ${count('current', LEAD_EVENTS)} (avant : ${count('previous', LEAD_EVENTS)}).`,
    `- Intentions (clic vers la prise de rendez-vous, tentative de formulaire) : ${count('current', INTENT_EVENTS)} (avant : ${count('previous', INTENT_EVENTS)}).`,
    `- Tous canaux confondus : ${count('current', LEAD_EVENTS, 'Direct') + count('current', LEAD_EVENTS)} leads Google + direct.`,
    '', '_Minimums : GA4 ne compte que les visiteurs qui acceptent les cookies._', '',
    '### Pages d\'entrée depuis Google (visites) et ce qu\'elles produisent', '', '| Page | Visites | Intentions | Leads |', '|---|---|---|---|');
  for (const r of g('current').landing.slice(0, 15)) {
    const ev = g('current').leadPages.filter((x) => x.keys[0] === r.keys[0]);
    const n = (names) => ev.filter((x) => names.includes(x.keys[1])).reduce((s, x) => s + x.value, 0);
    lines.push(`| ${r.keys[0]} | ${r.value} | ${n(INTENT_EVENTS)} | ${n(LEAD_EVENTS)} |`);
  }
  // Canaux : d'où viennent les visites et les demandes, tous canaux confondus.
  // Les liens LinkedIn portent utm_source=linkedin (voir contenu-pilot/RULES.md).
  const CHANNELS = [
    ['IA (ChatGPT, Perplexity, Gemini, Copilot, Claude)', (src) => /chatgpt|openai|perplexity|gemini|bard|copilot|claude\.ai|anthropic|you\.com|mistral|deepseek/i.test(src)],
    ['LinkedIn', (src) => /linkedin|lnkd/i.test(src)],
    ['Google (recherche)', (src, med) => /google/i.test(src) && med === 'organic'],
    ['Autres moteurs', (src, med) => med === 'organic'],
    ['Autres réseaux', (src, med) => /facebook|instagram|^ig$|t\.co|twitter|x\.com|youtube|tiktok|reddit|whatsapp|telegram/i.test(src) || med === 'social'],
    ['Direct ou inconnu', (src) => src === '(direct)' || src === '(not set)'],
    ['Autres sites (liens, annuaires, Trustpilot…)', () => true],
  ];
  const channelOf = (src, med) => CHANNELS.find(([, test]) => test(src, med))[0];
  const byChannel = (name) => {
    const out = new Map(CHANNELS.map(([c]) => [c, { visits: 0, intents: 0, leads: 0, sources: new Map() }]));
    for (const r of g(name)?.sources || []) {
      const c = out.get(channelOf(r.keys[0], r.keys[1]));
      c.visits += r.value; c.sources.set(r.keys[0], (c.sources.get(r.keys[0]) || 0) + r.value);
    }
    for (const r of g(name)?.sourceEvents || []) {
      const c = out.get(channelOf(r.keys[0], r.keys[1]));
      if (LEAD_EVENTS.includes(r.keys[2])) c.leads += r.value; else c.intents += r.value;
    }
    return out;
  };
  if (g('current').sources) {
    const cur = byChannel('current'), prev = byChannel('previous');
    lines.push('', '## Visites et demandes par canal (GA4, 28 jours, tous canaux)', '',
      '| Canal | Visites | Avant | Intentions | Leads | Principales sources |', '|---|---|---|---|---|---|');
    for (const [c, v] of cur) {
      if (!v.visits && !prev.get(c).visits && !v.intents && !v.leads) continue;
      const top = [...v.sources].sort((a, b) => b[1] - a[1]).slice(0, 3).map(([s, n]) => `${s} (${n})`).join(', ');
      lines.push(`| ${c} | ${v.visits} | ${prev.get(c).visits} | ${v.intents} | ${v.leads} | ${top || '-'} |`);
    }
    lines.push('', '_Une IA qui cite le site sans qu\'on clique ne laisse aucune trace ici : voir `seo-pilot/IA-CITATIONS.md`. La source déclarée dans le questionnaire Cal.com (bilan mensuel de `ventes-pilot/journal.md`) reste la mesure de référence des réservations par canal._');
  }
}

// Chaque changement du journal, mesuré : 28 jours avant le changement contre la période qui commence
// 3 jours après (le temps que Google relise la page), en moyenne par jour, face au témoin.
const journal = fs.existsSync('seo-pilot/journal.md') ? fs.readFileSync('seo-pilot/journal.md', 'utf8') : '';
const changes = new Map();
for (const m of journal.matchAll(/^### (\d{4}-\d{2}-\d{2}) : (\/\S*)/gm)) if (!changes.has(m[2])) changes.set(m[2], m[1]);
const addDays = (d, n) => iso(new Date(new Date(d) - -n * DAY));
function windowStats(filter, from, to) {
  const rows = daily.filter((r) => r.date >= from && r.date <= to && filter(r.page));
  const days = Math.round((new Date(to) - new Date(from)) / DAY) + 1;
  const impressions = sum(rows, 'impressions'), clicks = sum(rows, 'clicks');
  return { days, impressions, clicks, perDay: impressions / days, ctr: impressions ? clicks / impressions : 0, position: impressions ? sum(rows, 'posSum') / impressions : 0 };
}
const pct = (a, b) => (b ? `${a >= b ? '+' : ''}${fmt(((a - b) / b) * 100, 0)} %` : '-');
const tested = [...changes.keys()];
const testRows = [];
for (const [page, date] of changes) {
  const afterStart = addDays(date, 3), afterEnd = [addDays(date, 30), iso(end)].sort()[0];
  if (afterStart > iso(end) || addDays(date, 90) < iso(end)) continue;
  const beforeFrom = addDays(date, -28), beforeTo = addDays(date, -1);
  const isPage = (p) => p === page;
  // Témoin : les pages qui n'ont pas été modifiées dans le journal.
  const isControl = (p) => !tested.includes(p);
  const b = windowStats(isPage, beforeFrom, beforeTo), a = windowStats(isPage, afterStart, afterEnd);
  const cb = windowStats(isControl, beforeFrom, beforeTo), ca = windowStats(isControl, afterStart, afterEnd);
  // Effet net : l'évolution de la page, corrigée de celle du témoin sur les mêmes dates.
  const net = b.perDay && cb.perDay && ca.perDay ? ((a.perDay / b.perDay) / (ca.perDay / cb.perDay) - 1) * 100 : null;
  const elapsed = Math.round((end - new Date(date)) / DAY);
  const status = elapsed < 21 ? `en cours (J+${elapsed})` : a.impressions < 300 ? `trop peu de données (${a.impressions} impr.)` : 'mesurable';
  testRows.push(`| ${page} | ${date} | ${fmt(b.perDay)} → ${fmt(a.perDay)} (${pct(a.perDay, b.perDay)}) | ${pct(ca.perDay, cb.perDay)} | ${net === null ? '-' : `${net >= 0 ? '+' : ''}${fmt(net, 0)} %`} | ${fmt(b.ctr * 100)} → ${fmt(a.ctr * 100)} % (témoin ${fmt(cb.ctr * 100)} → ${fmt(ca.ctr * 100)} %) | ${b.impressions ? fmt(b.position) : '-'} → ${a.impressions ? fmt(a.position) : '-'} | ${status} |`);
}
lines.push('', '## Tests en cours : changements du journal mesurés avant / après, face au témoin', '',
  'Avant = 28 jours précédant le changement ; après = à partir de J+3, jusqu\'à 28 jours. Valeurs par jour. Le témoin = toutes les pages jamais modifiées dans le journal.', '',
  '| Page | Changement | Impressions / jour | Témoin | Effet net | Taux de clic | Position | Statut |', '|---|---|---|---|---|---|---|---|',
  ...(testRows.length ? testRows : ['| Aucun changement de moins de 90 jours | | | | | | | |']),
  '', '_Effet net = évolution de la page divisée par celle du témoin. Le taux de clic ne se compare qu\'à position proche (moins d\'une place d\'écart) : sinon, c\'est la position qui l\'explique._');
// Tests de titres (registre seo-pilot/tests.md) : la page testée avant / après son nouveau titre,
// face à un témoin apparié sur la position (les autres pages, les jours où elles étaient à ±2 places
// de la position de départ de la page testée), et la probabilité que le titre B fasse mieux que le
// titre A (lois bêta sur le taux de clic, tirages déterministes pour un résultat stable d'une semaine à l'autre).
const registry = fs.existsSync('seo-pilot/tests.md') ? fs.readFileSync('seo-pilot/tests.md', 'utf8') : '';
const abTests = [];
for (const line of registry.split('\n')) {
  // | ID | Page | Requête | Statut | Lancement | Fin prévue | …
  const c = line.split('|').map((s) => s.trim());
  if (c.length < 8 || !/^T\d+$/.test(c[1])) continue;
  abTests.push({ id: c[1], page: c[2].replace(/`/g, ''), query: c[3], status: c[4].toLowerCase(), start: c[5], end: c[6] });
}
function mulberry32(seed) {
  return () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
function gammaSample(shape, rnd) {
  // Marsaglia et Tsang (shape ≥ 1, toujours vrai ici : clics + 1 et non-clics + 1).
  const d = shape - 1 / 3, c = 1 / Math.sqrt(9 * d);
  for (;;) {
    let x, v;
    do { const u1 = rnd() || 1e-12, u2 = rnd(); x = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); v = 1 + c * x; } while (v <= 0);
    v = v * v * v; const u = rnd();
    if (u < 1 - 0.0331 * x ** 4 || Math.log(u) < 0.5 * x * x + d * (1 - v + Math.log(v))) return d * v;
  }
}
function probBetter(clicksA, imprA, clicksB, imprB, draws = 20000) {
  const rnd = mulberry32(42);
  const beta = (a, b) => { const x = gammaSample(a, rnd); return x / (x + gammaSample(b, rnd)); };
  let wins = 0;
  for (let i = 0; i < draws; i++) if (beta(clicksB + 1, imprB - clicksB + 1) > beta(clicksA + 1, imprA - clicksA + 1)) wins++;
  return wins / draws;
}
const testedPages = abTests.map((t) => t.page);
function bandStats(from, to, lo, hi) {
  // Témoin apparié : jours-pages hors pages testées dont la position du jour est dans [lo, hi].
  const rows = daily.filter((r) => r.date >= from && r.date <= to && !testedPages.includes(r.page) && r.impressions && r.posSum / r.impressions >= lo && r.posSum / r.impressions <= hi);
  const impressions = sum(rows, 'impressions'), clicks = sum(rows, 'clicks');
  return { impressions, clicks, ctr: impressions ? clicks / impressions : 0 };
}
const abRows = [];
for (const t of abTests.filter((x) => ['prévu', 'en cours'].includes(x.status))) {
  const today = iso(end);
  if (t.start > today) { abRows.push(`| ${t.id} | ${t.page} | prévu le ${t.start} | | | | | | | à lancer le ${t.start} si la page est toujours éligible |`); continue; }
  const elapsed = Math.round((end - new Date(t.start)) / DAY);
  const bFrom = addDays(t.start, -28), bTo = addDays(t.start, -1), aFrom = addDays(t.start, 3), aTo = [t.end, today].sort()[0];
  const isPage = (p) => p === t.page;
  const b = windowStats(isPage, bFrom, bTo), a = aFrom <= aTo ? windowStats(isPage, aFrom, aTo) : { impressions: 0, clicks: 0, perDay: 0, ctr: 0, position: 0 };
  const lo = Math.max(1, b.position - 2), hi = b.position + 2;
  const cb = bandStats(bFrom, bTo, lo, hi), ca = aFrom <= aTo ? bandStats(aFrom, aTo, lo, hi) : { ctr: 0 };
  const p = a.impressions ? probBetter(b.clicks, b.impressions, a.clicks, a.impressions) : null;
  const dPos = a.impressions && b.impressions ? a.position - b.position : 0;
  let read;
  if (elapsed < 21) read = `en cours (J+${elapsed}) : ne pas conclure avant J+21`;
  else if (dPos > 2) read = `revenir au titre A : la page a perdu ${fmt(dPos)} places`;
  else if (Math.abs(dPos) > 1) read = 'position changée de plus d\'une place : le taux de clic ne se compare pas, prolonger';
  else if (a.impressions < 100) read = `prolonger : ${a.impressions} impressions après (minimum 100)`;
  else if (p >= 0.9 && a.ctr - b.ctr > ca.ctr - cb.ctr) read = 'garder le titre B';
  else if (p <= 0.3) read = 'revenir au titre A';
  else read = elapsed < 56 ? 'prolonger (pas encore tranché)' : 'revenir au titre A : pas de gain net après 8 semaines';
  abRows.push(`| ${t.id} | ${t.page} | J+${elapsed} | ${fmt(b.perDay)} → ${fmt(a.perDay)} | ${b.clicks} → ${a.clicks} | ${fmt(b.ctr * 100)} → ${fmt(a.ctr * 100)} % | ${fmt(cb.ctr * 100)} → ${fmt(ca.ctr * 100)} % | ${b.impressions ? fmt(b.position) : '-'} → ${a.impressions ? fmt(a.position) : '-'} | ${p === null ? '-' : `${fmt(p * 100, 0)} %`} | ${read} |`);
}
lines.push('', '## Tests de titres (registre `seo-pilot/tests.md`)', '',
  'Avant = 28 jours précédant le lancement ; après = à partir de J+3. Témoin = les autres pages du site, les jours où leur position était à ±2 places de la position de départ de la page testée. P(B > A) = probabilité que le nouveau titre ait un meilleur taux de clic que l\'ancien.', '',
  '| Test | Page | Durée | Impressions / jour | Clics | Taux de clic | Témoin (taux de clic) | Position | P(B > A) | Lecture |', '|---|---|---|---|---|---|---|---|---|---|',
  ...(abRows.length ? abRows : ['| Aucun test prévu ou en cours | | | | | | | | | |']),
  '', '_La « lecture » applique les règles de `seo-pilot/tests.md` ; le chef la confirme ou non dans le registre et le journal._');
fs.writeFileSync(path.join(dir, 'latest.md'), lines.join('\n') + '\n');
console.log(`Relevé écrit : ${data.current.pages.length} pages, ${data.current.queries.length} couples page/requête.`);
