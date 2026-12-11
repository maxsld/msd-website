/**
 * ensure-content-language.mjs
 *
 * Bing lit la balise <meta http-equiv="content-language"> pour savoir à quelle
 * langue et à quel pays une page s'adresse (Google l'ignore, il se fie à
 * hreflang). On l'aligne sur <html lang> de chaque page suivie par git :
 * fr -> fr-FR, en -> en. Lancé par le hook pre-push, idempotent.
 *
 * Usage : node scripts/ensure-content-language.mjs [--dry-run]
 */

import { execSync } from "node:child_process";
import fs from "node:fs";

const MAP = { fr: "fr-FR", en: "en" };
const dryRun = process.argv.includes("--dry-run");

const files = execSync("git ls-files '*.html'", { encoding: "utf-8" }).split("\n").filter(Boolean);
let changed = 0;

for (const file of files) {
  if (file.startsWith("graphify-out/") || file.startsWith("scripts/") || !fs.existsSync(file)) continue;
  const html = fs.readFileSync(file, "utf-8");
  const lang = html.match(/<html[^>]*\blang="([a-z]{2})/i)?.[1]?.toLowerCase();
  const value = MAP[lang];
  if (!value) continue;

  const tag = `<meta http-equiv="content-language" content="${value}" />`;
  const existing = html.match(/<meta http-equiv="content-language"[^>]*>/i);
  let out;
  if (existing) {
    if (existing[0] === tag) continue;
    out = html.replace(existing[0], tag);
  } else {
    // Juste après <meta charset>, sinon en tête de <head>
    const charset = html.match(/<meta charset="[^"]*"\s*\/?>/i);
    if (charset) out = html.replace(charset[0], `${charset[0]}\n  ${tag}`);
    else if (/<head>/i.test(html)) out = html.replace(/<head>/i, `<head>\n  ${tag}`);
    else continue;
  }
  changed++;
  if (!dryRun) fs.writeFileSync(file, out);
}

console.log(`[content-language] ${changed} page(s) ${dryRun ? "à mettre à jour" : "mises à jour"}.`);
