/**
 * seo-pilot-questions.mjs
 *
 * Les recherches longues tapées sur Google, regroupées par question, avec la page qui y répond (ou pas).
 *
 * Historique :
 * - 2026-11-17 : méthode « GEO hack » transmise par Maxens (requêtes de 8 mots ou plus, 3 mois de Search Console).
 * - 2026-11-29 : élargi aux requêtes de 5 mots ou plus et aux questions (comment, combien, quel, pourquoi…).
 * - 2026-12-02 : préparation de la mise à jour principale de Google de décembre 2026, annoncée le 2026-11-24 sur
 *   le Search Status Dashboard (meilleure compréhension des questions longues et complexes). Décision de Maxens :
 *   1. toutes les recherches de 4 mots ou plus (et les questions), 90 jours ;
 *   2. regroupées par question, avec pour chaque groupe la page qui s'affiche et si elle y répond par une section ;
 *   3. le décompte de celles qui sont au-delà de la page 1 ;
 *   4. l'agence ajoute une section par question (titre = la question, réponse dans la première phrase)
 *      sur la page qui se classe, selon seo-pilot/PROMPT.md, point 10.
 *
 * Écrit seo-pilot/data/questions.md (lu par l'agence le lundi) et seo-pilot/data/questions.json.
 * Lancé le dimanche par seo-pilot.yml.
 *
 * Variables : GOOGLE_SERVICE_ACCOUNT_EMAIL, GOOGLE_SERVICE_ACCOUNT_PRIVATE_KEY, GSC_SITE_URL
 * (environnement, ou .env.analytics en local).
 */
import fs from 'node:fs';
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
// RE2 (syntaxe de Search Console) : 4 mots ou plus, ou une requête qui commence par un mot interrogatif.
const REGEX = '(?i)^(?:\\S+\\s+){3,}\\S+$|^(?:comment|combien|quel|quelle|quels|quelles|pourquoi|faut-il|peut-on|est-ce|qui|quand|how|what|which|why|who)\\s';
const isBrand = (q) => /msd/i.test(q);
const end = new Date(Date.now() - 3 * DAY);
const iso = (d) => d.toISOString().slice(0, 10);
const period = { startDate: iso(new Date(end - 90 * DAY)), endDate: iso(end) };

// ---------- 1. Relevé Search Console ----------
const client = new JWT({
  email: process.env.GOOGLE_SERVICE_ACCOUNT_EMAIL,
  key: process.env.GOOGLE_SERVICE_ACCOUNT_PRIVATE_KEY.replace(/\\n/g, '\n'),
  scopes: ['https://www.googleapis.com/auth/webmasters.readonly'],
});
const { token } = await client.getAccessToken();
const res = await fetch(`https://searchconsole.googleapis.com/webmasters/v3/sites/${encodeURIComponent(process.env.GSC_SITE_URL)}/searchAnalytics/query`, {
  method: 'POST',
  headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    ...period,
    type: 'web',
    dimensions: ['query', 'page'],
    dimensionFilterGroups: [{ filters: [{ dimension: 'query', operator: 'includingRegex', expression: REGEX }] }],
    rowLimit: 5000,
  }),
});
if (!res.ok) throw new Error(`Search Console ${res.status}: ${(await res.text()).slice(0, 300)}`);
const raw = ((await res.json()).rows || []).filter((r) => !isBrand(r.keys[0])).map((r) => ({
  query: r.keys[0].replace(/\s+/g, ' ').trim(),
  page: r.keys[1].replace(SITE, '').replace(/[#?].*$/, '') || '/',
  impressions: r.impressions,
  clicks: r.clicks,
  position: Math.round(r.position * 10) / 10,
}));

// Bruit : requêtes de veille (opérateurs booléens, site:, inurl:) ou prompts collés de plus de 40 mots.
const isNoise = (q) => /\b(or|and|not)\b.*\b(or|and)\b|(^|\s)-?site:|inurl:|intitle:/i.test(q) || q.split(' ').length > 40;

// Les ancres dupliquent une même page : une ligne par requête et par page.
const merged = new Map();
for (const r of raw) {
  const k = `${r.query}\u0000${r.page}`;
  const m = merged.get(k);
  if (!m) merged.set(k, { ...r });
  else { m.impressions = Math.max(m.impressions, r.impressions); m.clicks = Math.max(m.clicks, r.clicks); m.position = Math.min(m.position, r.position); }
}
const rows = [...merged.values()].sort((a, b) => b.impressions - a.impressions || a.position - b.position);
const keep = rows.filter((r) => !isNoise(r.query));
const noise = rows.filter((r) => isNoise(r.query));

// ---------- Pages : redirections et contenu local ----------
const redirects = new Map();
try {
  for (const r of JSON.parse(fs.readFileSync('vercel.json', 'utf8')).redirects || []) {
    const norm = (u) => (u.replace(SITE, '').replace(/\/?$/, '/') || '/');
    if (!redirects.has(norm(r.source))) redirects.set(norm(r.source), norm(r.destination));
  }
} catch { /* pas de vercel.json lisible */ }
const fileOf = (page) => {
  const p = page.replace(/^\//, '').replace(/\/$/, '');
  for (const f of [p ? `${p}/index.html` : 'index.html', p]) if (f && fs.existsSync(f) && fs.statSync(f).isFile()) return f;
  return null;
};
const resolvePage = (page) => {
  let p = page.endsWith('/') || /\.\w+$/.test(page) ? page : `${page}/`;
  for (let i = 0; i < 5 && !fileOf(p) && redirects.has(p); i++) p = redirects.get(p);
  return { page: p, exists: !!fileOf(p), redirected: p !== (page.endsWith('/') ? page : `${page}/`) };
};
const decode = (s) => s.replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
const pageCache = new Map();
const pageContent = (page) => {
  if (pageCache.has(page)) return pageCache.get(page);
  const f = fileOf(page);
  let out = { headings: [], text: '' };
  if (f) {
    const html = fs.readFileSync(f, 'utf8');
    const main = (html.match(/<main\b[\s\S]*?<\/main>/i) || [html])[0];
    const headings = [...main.matchAll(/<(h2|h3|summary)\b[^>]*>([\s\S]*?)<\/\1>/gi)].map((m) => decode(m[2].replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim());
    const text = decode(main.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
    out = { headings, text };
  }
  pageCache.set(page, out);
  return out;
};

// ---------- 2. Regroupement par question ----------
const STOP = new Set(('a au aux avec ce ces cet cette comment combien d de des du en est et faut il ils je la le les leur l ma mes mon ne ou où par pas peut pour pourquoi qu que quel quelle quelles quels qui quand sa se ses son sur ta tes ton tu un une vos votre vous nous on y est-ce peut-on faut-il quoi dans ont sont être avoir fait faire site web internet 2024 2025 2026 2027 the a an of to for in on is how what which why who do does my your best').split(' '));
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[’']/g, ' ').replace(/[^a-z0-9 ]+/g, ' ');
const tokens = (s) => [...new Set(norm(s).split(/\s+/).filter((w) => w.length > 1 && !STOP.has(w)).map((w) => (w.length > 5 ? w.slice(0, 6) : w.replace(/s$/, ''))))];
const jaccard = (a, b) => {
  const A = new Set(a), B = new Set(b);
  const inter = [...A].filter((x) => B.has(x)).length;
  return inter / (new Set([...A, ...B]).size || 1);
};
const QUESTION = /^(comment|combien|quel|quelle|quels|quelles|pourquoi|faut-il|peut-on|est-ce|qui|quand|how|what|which|why|who)\s|\?$/i;
const groups = [];
for (const r of keep) {
  const t = tokens(r.query);
  if (!t.length) continue;
  let g = groups.find((x) => jaccard(x.tokens, t) >= 0.6);
  if (!g) { g = { tokens: t, rows: [] }; groups.push(g); }
  g.rows.push(r);
}

// Couverture : la page qui s'affiche le plus répond-elle par une section (titre h2, h3 ou question de FAQ) ?
const coverage = (page, t) => {
  const { headings, text } = pageContent(page);
  if (!headings.length && !text) return 'page absente';
  const best = Math.max(0, ...headings.map((h) => { const H = new Set(tokens(h)); return t.filter((x) => H.has(x)).length / t.length; }));
  if (best >= 0.6) return 'section';
  const T = new Set(tokens(text));
  return t.filter((x) => T.has(x)).length / t.length >= 0.8 ? 'texte seulement' : 'absente';
};

const out = groups.map((g) => {
  const impressions = g.rows.reduce((s, r) => s + r.impressions, 0);
  const clicks = g.rows.reduce((s, r) => s + r.clicks, 0);
  const position = Math.min(...g.rows.map((r) => r.position));
  // Page qui porte le groupe : celle qui a le plus d'impressions, après redirection.
  const byPage = new Map();
  for (const r of g.rows) { const p = resolvePage(r.page); const k = p.page; byPage.set(k, { ...p, impressions: (byPage.get(k)?.impressions || 0) + r.impressions }); }
  const main = [...byPage.values()].sort((a, b) => b.impressions - a.impressions)[0];
  const label = (g.rows.find((r) => QUESTION.test(r.query)) || g.rows[0]).query;
  const cov = main.exists ? coverage(main.page, g.tokens) : 'page absente';
  const generic = ['/', '/blog/'].includes(main.page);
  // Toutes les impressions viennent d'une page retirée (villes hors zone du 2026-10-30, articles fusionnés) :
  // la question ne doit pas être reprise telle quelle sur la page cible, sauf si elle y correspond vraiment.
  const allRedirected = g.rows.every((r) => resolvePage(r.page).redirected);
  const action = allRedirected ? 'À juger : vient d\'une page retirée (hors zone ou fusionnée), ignorer si hors stratégie'
    : !main.exists || generic ? 'Nouvelle page ou article (aucune page dédiée ne se classe)'
    : cov === 'section' ? (position > 10 ? 'Renforcer la section existante (réponse en première phrase, preuves)' : 'Rien : déjà en page 1 avec une section')
    : 'Ajouter une section (titre = la question, réponse dans la première phrase)';
  return { question: label, variantes: g.rows.length, impressions, clicks, position, page: main.page, redirigee: main.redirected, pages: byPage.size, couverture: cov, action, requetes: g.rows.map((r) => r.query).slice(0, 8) };
}).sort((a, b) => b.impressions - a.impressions || a.position - b.position);

// ---------- 3. Décompte ----------
const uniqueQueries = new Map();
for (const r of keep) { const u = uniqueQueries.get(r.query); if (!u || r.position < u.position) uniqueQueries.set(r.query, r); }
const nQueries = uniqueQueries.size;
const nPast1 = [...uniqueQueries.values()].filter((r) => r.position > 10).length;
const retired = out.filter((g) => g.action.startsWith('À juger'));
const toTreat = out.filter((g) => !g.action.startsWith('Rien') && !g.action.startsWith('À juger'));
const past1Groups = out.filter((g) => g.position > 10);
const noSection = out.filter((g) => g.couverture !== 'section');

const cell = (s) => String(s).replace(/\|/g, '/');
const md = [
  '# Questions et recherches longues tapées sur Google',
  '',
  `Relevé automatique de \`scripts/seo-pilot-questions.mjs\` (Search Console, recherche web, ${period.startDate} → ${period.endDate}) : recherches de 4 mots ou plus et questions, hors marque. ` +
    'Préparation de la mise à jour principale de Google de décembre 2026, annoncée le 2026-11-24 (questions longues et complexes). Mode d\'emploi : `seo-pilot/PROMPT.md`, point 10.',
  '',
  '## En chiffres',
  '',
  '| | |',
  '|---|---|',
  `| Recherches de 4 mots ou plus (uniques, hors bruit) | ${nQueries} |`,
  `| … dont au-delà de la page 1 (meilleure position > 10) | ${nPast1} |`,
  `| Groupes de questions | ${out.length} |`,
  `| Groupes au-delà de la page 1 | ${past1Groups.length} |`,
  `| Groupes sans section qui y répond sur la page qui se classe | ${noSection.length} |`,
  `| Groupes à traiter (section à ajouter ou à renforcer, ou page à créer) | ${toTreat.length} |`,
  `| Groupes venus de pages retirées (à juger, souvent hors zone) | ${retired.length} |`,
  `| Lignes écartées comme bruit (veille, opérateurs, prompts collés) | ${noise.length} |`,
  '',
  '## Groupes à traiter, par impressions',
  '',
  'Couverture : « section » = un titre h2/h3 ou une question de FAQ de la page répond déjà ; « texte seulement » = les mots sont dans la page mais sans section dédiée ; « absente » = la page ne traite pas la question.',
  '',
  '| Question (formulation la plus vue) | Var. | Impr. | Clics | Meilleure pos. | Page qui se classe | Couverture | Action |',
  '|---|---|---|---|---|---|---|---|',
  ...toTreat.slice(0, 80).map((g) => `| ${cell(g.question)} | ${g.variantes} | ${g.impressions} | ${g.clicks} | ${g.position} | \`${g.page}\`${g.redirigee ? ' (via redirection)' : ''} | ${g.couverture} | ${g.action} |`),
  toTreat.length > 80 ? `\n… et ${toTreat.length - 80} autres groupes dans \`seo-pilot/data/questions.json\`.` : '',
  '',
  '## Venus de pages retirées (à juger)',
  '',
  'Impressions captées par des pages redirigées (villes hors zone retirées le 2026-10-30, articles fusionnés). On ne les reprend que si la question correspond à la page cible et à la stratégie (cible, zone).',
  '',
  '| Question | Impr. | Meilleure pos. | Redirigée vers |',
  '|---|---|---|---|',
  ...retired.slice(0, 25).map((g) => `| ${cell(g.question)} | ${g.impressions} | ${g.position} | \`${g.page}\` |`),
  '',
  '## Déjà en page 1 avec une section',
  '',
  '| Question | Impr. | Clics | Meilleure pos. | Page |',
  '|---|---|---|---|---|',
  ...out.filter((g) => g.action.startsWith('Rien')).slice(0, 30).map((g) => `| ${cell(g.question)} | ${g.impressions} | ${g.clicks} | ${g.position} | \`${g.page}\` |`),
  '',
  '## Bruit (ignoré)',
  '',
  '| Requête | Page | Impr. | Position |',
  '|---|---|---|---|',
  ...noise.slice(0, 30).map((r) => `| ${cell(r.query.length > 140 ? r.query.slice(0, 139) + '…' : r.query)} | \`${r.page}\` | ${r.impressions} | ${r.position} |`),
  '',
];
fs.mkdirSync('seo-pilot/data', { recursive: true });
fs.writeFileSync('seo-pilot/data/questions.md', md.join('\n'));
fs.writeFileSync('seo-pilot/data/questions.json', JSON.stringify({ periode: period, recherches: nQueries, au_dela_page_1: nPast1, groupes: out }, null, 1));
console.log(`questions.md : ${nQueries} recherches de 4 mots ou plus, ${nPast1} au-delà de la page 1, ${out.length} groupes, ${toTreat.length} à traiter, ${retired.length} venus de pages retirées, ${noSection.length} sans section`);
