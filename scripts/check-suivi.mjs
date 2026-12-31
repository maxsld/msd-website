// Vérifie seo-pilot/suivi.json, lu par l'onglet SEO du dashboard de Maxens.
// Usage : node scripts/check-suivi.mjs
// Erreur (sortie 1) : le fichier serait mal lu. Avertissement : bilan en retard, suivi trop vieux, message trop long.
import { readFileSync } from 'node:fs';

const root = new URL('../seo-pilot/', import.meta.url);
const errors = [];
const warnings = [];
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const isDate = (v) => typeof v === 'string' && DATE.test(v) && !Number.isNaN(Date.parse(v)) && new Date(v).toISOString().startsWith(v);
const isText = (v) => typeof v === 'string' && v.trim() !== '';
const need = (ok, message) => { if (!ok) errors.push(message); };
const days = (from, to) => Math.round((Date.parse(to) - Date.parse(from)) / 86_400_000);
const today = new Date().toISOString().slice(0, 10);

let suivi;
try {
  suivi = JSON.parse(readFileSync(new URL('suivi.json', root), 'utf8'));
} catch (error) {
  console.error(`❌ suivi.json illisible : ${error.message}`);
  process.exit(1);
}

need(isDate(suivi.majLe), 'majLe : date AAAA-MM-JJ attendue');
if (isDate(suivi.majLe) && days(suivi.majLe, today) > 8) warnings.push(`majLe date du ${suivi.majLe}, à mettre à jour`);

const p = suivi.priorite ?? {};
need(/^\d{4}-(0[1-9]|1[0-2])$/.test(p.mois ?? ''), 'priorite.mois : AAAA-MM attendu');
need(['proposee', 'validee'].includes(p.statut), 'priorite.statut : proposee ou validee');
for (const key of ['titre', 'pourquoi', 'mesure', 'depart', 'objectif']) need(isText(p[key]), `priorite.${key} : texte manquant`);

need(isDate(suivi.prochaineSemaine?.du), 'prochaineSemaine.du : date attendue');
const planned = suivi.prochaineSemaine?.actions;
need(Array.isArray(planned) && planned.every(isText), 'prochaineSemaine.actions : liste de textes attendue');
if (Array.isArray(planned) && planned.length > 5) warnings.push(`prochaineSemaine : ${planned.length} actions, 5 au plus`);

need(Array.isArray(suivi.aToi), 'aToi : liste attendue');
for (const [i, item] of (Array.isArray(suivi.aToi) ? suivi.aToi : []).entries()) need(isText(item?.texte) && isDate(item?.depuis), `aToi[${i}] : texte et depuis attendus`);
if (suivi.aToi?.length > 3) warnings.push(`aToi : ${suivi.aToi.length} demandes, 3 au plus`);
need(typeof suivi.note === 'string', 'note : texte attendu (vide si rien à dire)');

const STATUTS = ['en_mesure', 'gagnante', 'neutre', 'perdante', 'non_mesurable'];
const counts = Object.fromEntries(STATUTS.map((s) => [s, 0]));
need(Array.isArray(suivi.actions) && suivi.actions.length > 0, 'actions : liste non vide attendue');
for (const [i, a] of (Array.isArray(suivi.actions) ? suivi.actions : []).entries()) {
  const label = `actions[${i}] (${a?.date ?? '?'} ${a?.titre ?? '?'})`;
  need(isDate(a?.date), `${label} : date attendue`);
  for (const key of ['titre', 'type']) need(isText(a?.[key]), `${label} : ${key} manquant`);
  for (const key of ['page', 'depart', 'resultat', 'bilanLe']) need(typeof a?.[key] === 'string', `${label} : ${key} doit être un texte (vide possible)`);
  need(STATUTS.includes(a?.statut), `${label} : statut inconnu « ${a?.statut} »`);
  if (STATUTS.includes(a?.statut)) counts[a.statut] += 1;
  if (a?.bilanLe) need(isDate(a.bilanLe), `${label} : bilanLe doit être une date`);
  if (a?.statut === 'en_mesure') {
    need(isDate(a.bilanLe), `${label} : bilanLe obligatoire tant que l'action est en mesure`);
    if (isDate(a.bilanLe) && days(a.bilanLe, today) > 7) warnings.push(`bilan en retard depuis le ${a.bilanLe} : ${a.titre}`);
  }
  if (['gagnante', 'perdante', 'neutre'].includes(a?.statut)) need(isText(a.resultat), `${label} : resultat obligatoire quand l'action est jugée`);
}

try {
  const report = readFileSync(new URL('last-report.md', root), 'utf8').trim();
  if (report.length > 500) warnings.push(`last-report.md : ${report.length} caractères, 500 au plus`);
} catch { warnings.push('last-report.md introuvable'); }

for (const w of warnings) console.log(`⚠️  ${w}`);
for (const e of errors) console.error(`❌ ${e}`);
if (errors.length) process.exit(1);
console.log(`✅ suivi.json : ${suivi.actions.length} actions (${STATUTS.map((s) => `${s} ${counts[s]}`).join(', ')})`);
