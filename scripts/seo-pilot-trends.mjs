/**
 * seo-pilot-trends.mjs
 *
 * Relevé Google Trends (France, 12 mois) pour la revue éditoriale mensuelle de
 * l'agence SEO. Écrit seo-pilot/data/trends.md :
 *   - la tendance de chaque sujet suivi (13 dernières semaines vs les 39 d'avant) ;
 *   - les recherches qui montent autour des sujets principaux.
 *
 * Google Trends n'a pas d'API officielle : on passe par l'API des widgets du
 * site, avec un cookie de session, et on dégrade proprement si elle refuse.
 * Lancé chaque dimanche par .github/workflows/seo-pilot.yml (4 chances par mois
 * d'avoir des chiffres frais avant la revue éditoriale du 1er lundi). Trends refuse
 * souvent (429) : nouveaux essais espacés, puis reprise du dernier chiffre réussi
 * avec sa date, jamais un « indisponible » par-dessus une donnée valable.
 */
import fs from 'node:fs';
import path from 'node:path';

// Sujets suivis, par groupe de la stratégie. La santé esthétique est le cœur :
// ce que les patients cherchent dit aux médecins ce que leur site doit expliquer.
const TOPICS = {
  'Santé esthétique': [
    'médecine esthétique', 'acide hyaluronique', 'botox', 'skinbooster', 'polynucléotides',
    'biostimulateur', 'lifting sans chirurgie', 'chirurgie esthétique', 'épilation laser', 'dermatologue esthétique',
  ],
  'Landing page et sites': ['landing page', 'création site internet', 'refonte site internet', 'site vitrine', 'agence web'],
  'Visibilité IA': ['référencement chatgpt', 'référencement naturel', 'google business profile', 'avis google', 'seo local'],
};
// Sujets dont on relève les recherches montantes (une requête Trends chacun).
const RELATED_SEEDS = ['médecine esthétique', 'acide hyaluronique', 'chirurgie esthétique', 'site internet médecin', 'landing page', 'création site internet'];

const UA = { 'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)' };
const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const strip = (raw) => JSON.parse(raw.replace(/^\)\]\}',?\s*/, ''));

// Pause entre deux appels, avec un peu de hasard : Trends refuse (429) les rafales régulières.
const PAUSE_MS = Number(process.env.TRENDS_PAUSE_MS || 6000);
const breathe = () => pause(PAUSE_MS + Math.floor(Math.random() * PAUSE_MS));
// Attentes avant chaque nouvel essai après un refus (429) : 30 s, 75 s, 150 s.
const RETRY_WAITS_MS = [30000, 75000, 150000];
const DEADLINE = Date.now() + Number(process.env.TRENDS_BUDGET_MS || 9 * 60000);

// Trends exige un cookie de session (NID) sinon il renvoie 429.
let cookie = null;
async function headers() {
  if (cookie === null) {
    const res = await fetch('https://trends.google.com/trends/explore?geo=FR&hl=fr', { headers: UA });
    cookie = (res.headers.getSetCookie?.() || []).map((c) => c.split(';')[0]).join('; ');
  }
  return { ...UA, ...(cookie ? { Cookie: cookie } : {}) };
}

// Appel avec nouveaux essais : sur 429 (ou erreur réseau), on attend, on reprend un cookie neuf et on réessaie.
async function getTrends(url, label) {
  for (let attempt = 0; ; attempt++) {
    let status;
    try {
      const res = await fetch(url, { headers: await headers() });
      if (res.ok) return strip(await res.text());
      status = res.status;
    } catch (e) {
      status = e.message;
    }
    const retryable = status === 429 || typeof status === 'string' || status >= 500;
    // Plafond de durée totale : passé ce délai, plus de nouvel essai (le workflow a ses propres limites).
    const late = Date.now() + RETRY_WAITS_MS[attempt] > DEADLINE;
    if (!retryable || attempt >= RETRY_WAITS_MS.length || late) throw new Error(`${label} ${status}`);
    console.log(`  ${label} ${status} : nouvel essai dans ${RETRY_WAITS_MS[attempt] / 1000} s`);
    await pause(RETRY_WAITS_MS[attempt]);
    cookie = null;
  }
}

async function explore(keywords) {
  const req = { comparisonItem: keywords.map((keyword) => ({ keyword, geo: 'FR', time: 'today 12-m' })), category: 0, property: '' };
  const data = await getTrends(`https://trends.google.com/trends/api/explore?hl=fr&tz=-60&req=${encodeURIComponent(JSON.stringify(req))}`, 'explore');
  return data.widgets || [];
}

async function widgetData(kind, widget) {
  const url = `https://trends.google.com/trends/api/widgetdata/${kind}?hl=fr&tz=-60&req=${encodeURIComponent(JSON.stringify(widget.request))}&token=${encodeURIComponent(widget.token)}`;
  return getTrends(url, kind);
}

// Tendance = moyenne des 13 dernières semaines rapportée à celle des 39 précédentes.
async function trendBatch(keywords) {
  const widget = (await explore(keywords)).find((w) => w.id === 'TIMESERIES');
  if (!widget) throw new Error('pas de série temporelle');
  const timeline = (await widgetData('multiline', widget)).default?.timelineData || [];
  const out = {};
  keywords.forEach((k, i) => {
    const v = timeline.map((p) => Number(p.value?.[i] ?? 0));
    if (v.length < 20) return (out[k] = null);
    const avg = (a) => a.reduce((s, x) => s + x, 0) / (a.length || 1);
    const recent = avg(v.slice(-13)), older = avg(v.slice(0, -13)) || 1;
    out[k] = { ratio: recent / older, level: Math.round(recent) };
  });
  return out;
}

async function rising(seed) {
  const widget = (await explore([seed])).find((w) => w.id === 'RELATED_QUERIES');
  if (!widget) return [];
  const lists = (await widgetData('relatedsearches', widget)).default?.rankedList || [];
  return (lists[1]?.rankedKeyword || []).slice(0, 8).map((k) => `${k.query} (${k.formattedValue})`);
}

// Dernier relevé réussi de chaque sujet, lu dans le fichier précédent : si Trends refuse
// aujourd'hui, on le reprend avec sa date au lieu d'écrire « indisponible » par-dessus.
const OUT = path.join('seo-pilot', 'data', 'trends.md');
const today = new Date().toISOString().slice(0, 10);
const previous = { rows: {}, rising: {} };
if (fs.existsSync(OUT)) {
  const old = fs.readFileSync(OUT, 'utf8');
  const oldDate = (old.match(/^# Google Trends du (\d{4}-\d{2}-\d{2})/m) || [])[1] || 'date inconnue';
  for (const m of old.matchAll(/^\| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|(?: ([^|]+?) \|)?$/gm)) {
    const [, k, dir, level, date] = m;
    if (k === 'Sujet' || k.startsWith('---') || dir.startsWith('indisponible')) continue;
    previous.rows[k] = { dir, level, date: (date || oldDate).replace(/ \(repris\)$/, '') };
  }
  for (const m of old.matchAll(/^- \*\*(.+?)\*\* : (.+?)(?: _\(relevé du (\d{4}-\d{2}-\d{2})\)_)?$/gm)) {
    const [, seed, text, date] = m;
    if (!text.startsWith('indisponible')) previous.rising[seed] = { text, date: date || oldDate };
  }
}

const lines = [];
let fresh = 0, reused = 0, missing = 0, failures = 0;
for (const [group, keywords] of Object.entries(TOPICS)) {
  lines.push(`## ${group}`, '', '| Sujet | Tendance | Niveau | Relevé |', '|---|---|---|---|');
  for (let i = 0; i < keywords.length; i += 5) {
    const batch = keywords.slice(i, i + 5);
    try {
      const res = await trendBatch(batch);
      for (const k of batch) {
        const r = res[k];
        const dir = !r ? 'données insuffisantes' : r.ratio >= 1.15 ? `en hausse (×${r.ratio.toFixed(2)})` : r.ratio <= 0.85 ? `en baisse (×${r.ratio.toFixed(2)})` : 'stable';
        lines.push(`| ${k} | ${dir} | ${r ? r.level : '-'} | ${today} |`);
        fresh++;
      }
    } catch (e) {
      failures++;
      console.log(`  ${batch.join(', ')} : refusé (${e.message})`);
      for (const k of batch) {
        const p = previous.rows[k];
        if (p) { lines.push(`| ${k} | ${p.dir} | ${p.level} | ${p.date} (repris) |`); reused++; }
        else { lines.push(`| ${k} | indisponible (${e.message}) | - | - |`); missing++; }
      }
    }
    await breathe();
  }
  lines.push('');
}
lines.push('## Recherches qui montent', '');
for (const seed of RELATED_SEEDS) {
  try {
    const list = await rising(seed);
    lines.push(`- **${seed}** : ${list.length ? list.join(', ') : 'rien de notable'}`);
  } catch (e) {
    failures++;
    const p = previous.rising[seed];
    lines.push(p ? `- **${seed}** : ${p.text} _(relevé du ${p.date})_` : `- **${seed}** : indisponible (${e.message})`);
  }
  await breathe();
}

const total = fresh + reused + missing;
const head = [
  `# Google Trends du ${today} (France, 12 mois)`,
  '',
  'Tendance : moyenne des 13 dernières semaines comparée aux 39 précédentes. Niveau : intérêt relatif récent (0 à 100) au sein de son groupe. Relevé : date du chiffre ; « (repris) » = Google a refusé ce jour-là, le chiffre est celui du dernier relevé réussi.',
  '',
  `Couverture : ${fresh}/${total} sujets relevés aujourd'hui, ${reused} repris d'un relevé précédent, ${missing} sans donnée.`,
  '',
];
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, [...head, ...lines].join('\n') + '\n');
console.log(`Relevé Google Trends écrit : ${fresh}/${total} frais, ${reused} repris, ${missing} sans donnée (${failures} appel(s) refusé(s) après nouveaux essais).`);
