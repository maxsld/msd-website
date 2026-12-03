/**
 * seo-pilot-comparaisons.mjs
 *
 * Les recherches de comparaison (« X vs Y », « alternative à X », « comparatif », « meilleure agence »,
 * « différence entre », « X ou Y »…) pour lesquelles Google affiche déjà msd-media.com.
 * Ce sont les recherches les plus proches d'une décision d'achat : la personne choisit entre plusieurs options.
 *
 * Historique : 2026-12-03, méthode transmise par Maxens (filtre regex dans Search Console, adapté au français).
 * Premier relevé à la main (2026-06-06 → 2026-12-01) : le groupe « agences landing page » (« top 10 agences
 * landing page » en position 2 à 3, « easyweb agency alternatives » en position 1) venait d'anciens comparatifs
 * redirigés vers /creation-landing-page/ ; redirections repointées le jour même vers
 * /blog/articles/meilleures-agences-landing-page/. « avis » est exclu : en français il désigne surtout les avis
 * Google (sujet santé), pas une comparaison.
 *
 * Écrit seo-pilot/data/comparaisons.md (lu par l'agence le lundi, PROMPT.md point 10 bis). Lancé le dimanche par
 * seo-pilot.yml. Aucun appel à une IA.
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
const DAYS = 90;
// RE2 (syntaxe de Search Console). Français et anglais.
const REGEX = '(?i)(\\bvs\\b|versus|compar|alternative|concurren|au lieu d|plut[oô]t que|rempla[cç]|mieux que|meilleur|diff[ée]rence|\\bou\\b|\\btop\\s?\\d|classement|instead of|better than|switch|quel(le)?s? (agence|prestataire|freelance|outil|cms|solution|plateforme))';
const end = new Date(Date.now() - 3 * DAY);
const iso = (d) => d.toISOString().slice(0, 10);
const period = { startDate: iso(new Date(end - DAYS * DAY)), endDate: iso(end) };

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
    ...period, type: 'web', dimensions: ['query', 'page'], rowLimit: 5000,
    dimensionFilterGroups: [{ filters: [{ dimension: 'query', operator: 'includingRegex', expression: REGEX }] }],
  }),
});
if (!res.ok) throw new Error(`Search Console ${res.status}: ${(await res.text()).slice(0, 300)}`);

// Bruit : marque, opérateurs de veille (site:, inurl:), prompts collés, « où » de lieu (« ou trouver »).
const JS_REGEX = new RegExp(REGEX.replace('(?i)', ''), 'i');
const isNoise = (q) => /msd/i.test(q) || /(^|\s)-?site:|inurl:|intitle:/i.test(q) || q.split(' ').length > 30
  || !JS_REGEX.test(q.replace(/\bou (trouver|acheter|faire|aller|se)\b/gi, ' '));

// Une ligne par requête (les ancres #… d'une même page sont fusionnées), avec la page qui reçoit le plus d'impressions.
const byQuery = new Map();
for (const r of (await res.json()).rows || []) {
  const query = r.keys[0].replace(/\s+/g, ' ').trim();
  if (isNoise(query)) continue;
  const page = r.keys[1].replace(SITE, '').replace(/[#?].*$/, '') || '/';
  const g = byQuery.get(query) || { query, impressions: 0, clicks: 0, posw: 0, pages: new Map() };
  g.impressions += r.impressions; g.clicks += r.clicks; g.posw += r.position * r.impressions;
  g.pages.set(page, (g.pages.get(page) || 0) + r.impressions);
  byQuery.set(query, g);
}

// Où mène aujourd'hui la page affichée par Google (redirections de vercel.json).
const redirects = new Map();
const normUrl = (u) => (u.replace(SITE, '').replace(/\/?$/, '/') || '/');
try {
  for (const r of JSON.parse(fs.readFileSync('vercel.json', 'utf8')).redirects || []) {
    const [src, dst] = [normUrl(r.source), normUrl(r.destination)];
    if (src !== dst && !redirects.has(src)) redirects.set(src, dst); // les redirections /x → /x/ ne comptent pas
  }
} catch { /* pas de vercel.json lisible */ }
const exists = (p) => { const f = p.replace(/^\//, '').replace(/\/$/, ''); return fs.existsSync(f ? `${f}/index.html` : 'index.html') || (f && fs.existsSync(f)); };
const resolve = (page) => { let p = /\.\w+$/.test(page) ? page : normUrl(page); for (let i = 0; i < 5 && !exists(p) && redirects.has(p); i++) p = redirects.get(p); return p; };
const isComparisonPage = (p) => /compar|meilleur|\bvs\b|-vs-|-ou-|alternative|top-\d|classement|versus/.test(p);

const rows = [...byQuery.values()].map((g) => {
  const position = Math.round((g.posw / g.impressions) * 10) / 10;
  const shown = [...g.pages.entries()].sort((a, b) => b[1] - a[1])[0][0];
  const now = resolve(shown);
  const redirected = normUrl(now) !== normUrl(shown);
  let action;
  if (!exists(now)) action = 'Page introuvable : vérifier la redirection';
  // Une page retirée qui comparait et qui mène à une page qui ne compare pas perd l'intention ; les autres retraits
  // (villes hors zone, fusions) sont des décisions passées : on n'y revient pas.
  else if (redirected && isComparisonPage(shown) && !isComparisonPage(now)) action = 'Comparatif retiré, redirigé vers une page qui ne compare pas : proposer à Maxens une destination comparative';
  else if (redirected && !isComparisonPage(now)) action = 'Rien (page retirée, décision passée)';
  else if (redirected) action = 'Redirigée vers un comparatif : suivre';
  else if (g.impressions < 5) action = 'Rien (moins de 5 impressions)';
  else if (g.clicks === 0 && (position <= 20 || g.impressions >= 20)) action = isComparisonPage(now) ? 'Comparatif sans clic : enrichir (tableau, prix publics, pour et contre)' : 'Page générique : ajouter une section comparative, ou un comparatif dédié si le volume le justifie';
  else action = 'Rien';
  return { query: g.query, impressions: g.impressions, clicks: g.clicks, position, shown, now: redirected ? now : '', action };
}).sort((a, b) => b.impressions - a.impressions || a.position - b.position);

const total = rows.reduce((s, r) => s + r.impressions, 0);
const clicks = rows.reduce((s, r) => s + r.clicks, 0);
const toTreat = rows.filter((r) => !r.action.startsWith('Rien') && r.action !== 'Redirigée vers un comparatif : suivre');
const cell = (s) => String(s).replace(/\|/g, '/');
const line = (r) => `| ${cell(r.query)} | ${r.impressions} | ${r.clicks} | ${r.position} | ${r.shown}${r.now ? ` → ${r.now}` : ''} | ${r.action} |`;
const head = '| Recherche | Impressions | Clics | Position | Page affichée (→ destination actuelle) | Action |\n|---|---|---|---|---|---|';

const md = `# Recherches de comparaison (Search Console)

Relevé du ${iso(new Date())}, période ${period.startDate} → ${period.endDate} (${DAYS} jours). Recherches où l'internaute compare des options (« vs », « alternative », « comparatif », « meilleure », « différence », « X ou Y », « top 10 »…), hors marque. Méthode : \`PROMPT.md\`, point 10 bis.

## En chiffres

| | |
|---|---|
| Recherches de comparaison | ${rows.length} |
| Impressions | ${total} |
| Clics | ${clicks} |
| À traiter | ${toTreat.length} |

## À traiter (par impressions)

${toTreat.length ? `${head}\n${toTreat.slice(0, 40).map(line).join('\n')}` : 'Rien à traiter cette semaine.'}

## Toutes les recherches de comparaison

${rows.length ? `${head}\n${rows.slice(0, 80).map(line).join('\n')}` : 'Aucune.'}
`;
fs.mkdirSync('seo-pilot/data', { recursive: true });
fs.writeFileSync('seo-pilot/data/comparaisons.md', md);
console.log(`comparaisons.md écrit : ${rows.length} recherches, ${total} impressions, ${toTreat.length} à traiter.`);
