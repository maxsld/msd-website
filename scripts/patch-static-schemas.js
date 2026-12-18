#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const ROOT = process.cwd();
const SITE_URL = 'https://msd-media.com';

const EXCLUDED_PREFIXES = ['blog/', 'etudes-de-cas/', 'node_modules/', 'graphify-out/', 'kit/', 'kits/', 'scripts/', 'docs/', '.git/', '.claude/'];
const EXCLUDED_FILES = new Set([
  // L'accueil a déjà ses propres schémas (Organization, WebSite) : pas de doublon.
  'index.html',
  'en/index.html',
  '404.html',
  '404/index.html',
  'terms/mentions.html',
  'terms/politique-confidentialite.html',
  'confirmation-contact/index.html',
  'confirmation-reservation-appel/index.html'
]);

const SERVICE_PATH_RE =
  /^(index\.html|agence-web-[^/]+\/index\.html|creation-site-[^/]+\/index\.html|landing-page-[^/]+\/index\.html|seo-local-[^/]+\/index\.html|audit-seo-[^/]+\/index\.html|refonte-site-web-[^/]+\/index\.html|tarifs-site-web-[^/]+\/index\.html)$/;

function walkHtmlFiles(dir, rel = '') {
  const full = path.join(dir, rel);
  const entries = fs.readdirSync(full, { withFileTypes: true });
  const out = [];
  for (const e of entries) {
    const relPath = path.join(rel, e.name);
    if (e.isDirectory()) {
      out.push(...walkHtmlFiles(dir, relPath));
    } else if (e.isFile() && e.name.endsWith('.html')) {
      out.push(relPath.replace(/\\/g, '/'));
    }
  }
  return out;
}

function cleanText(input = '') {
  return String(input)
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function getCanonicalUrl(html, relPath) {
  const m = html.match(/<link[^>]+rel="canonical"[^>]+href="([^"]+)"/i);
  if (m) return m[1].trim();
  if (relPath === 'index.html') return `${SITE_URL}/`;
  return `${SITE_URL}/${relPath.replace(/\/index\.html$/, '/')}`;
}

function getPageTitle(html, relPath) {
  const m = html.match(/<title>([\s\S]*?)<\/title>/i);
  if (m) return cleanText(m[1]) || 'MSD Media';
  return relPath === 'index.html' ? 'MSD Media' : relPath.replace(/\/index\.html$/, '').replace(/-/g, ' ');
}

function inferLocality(relPath) {
  const lower = relPath.toLowerCase();
  if (lower.includes('geneve')) return { city: 'Genève', country: 'Suisse' };
  if (lower.includes('chambery')) return { city: 'Chambéry', country: 'France' };
  if (lower.includes('strasbourg')) {
    return {
      city: 'Strasbourg',
      region: 'Alsace',
      postalCode: '67000',
      geo: { latitude: 48.5734, longitude: 7.7521 }
    };
  }
  return {
    city: 'Annecy',
    region: 'Haute-Savoie',
    postalCode: '74000',
    geo: { latitude: 45.8992, longitude: 6.1294 }
  };
}

function getServiceType(relPath) {
  const lower = relPath.toLowerCase();
  if (lower.includes('landing-page')) return 'Création de landing page';
  if (lower.includes('seo-local') || lower.includes('audit-seo')) return 'SEO local';
  if (lower.includes('refonte-site-web')) return 'Refonte de site web';
  if (lower.includes('tarifs-site-web')) return 'Conseil tarifaire création de site web';
  if (lower.includes('creation-site')) return 'Création de site web';
  if (lower.includes('agence-web')) return 'Services d’agence web';
  return 'Création de site web';
}

function shortenBreadcrumbLabel(title) {
  const firstSegment = String(title).split(/\s*[|—]\s*/)[0].trim();
  return firstSegment || title;
}

function breadcrumbJsonLd(canonical, title) {
  const pathPart = canonical.replace(SITE_URL, '').replace(/\/+$/, '/');
  const isHome = pathPart === '/';
  const items = [
    {
      '@type': 'ListItem',
      position: 1,
      name: 'Accueil',
      item: `${SITE_URL}/`
    }
  ];
  if (!isHome) {
    items.push({
      '@type': 'ListItem',
      position: 2,
      name: shortenBreadcrumbLabel(title),
      item: canonical
    });
  }
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items
  };
}

function localBusinessJsonLd(canonical, relPath) {
  // Adresse réelle unique (Annecy) sur toutes les pages : une LocalBusiness ne doit
  // jamais revendiquer une adresse dans une ville où l'entreprise n'a pas de local.
  // La ville de la page reste présente via areaServed.
  const loc = inferLocality(relPath);
  return {
    '@context': 'https://schema.org',
    '@type': 'LocalBusiness',
    '@id': `${SITE_URL}/#localbusiness`,
    name: 'MSD Media',
    url: `${SITE_URL}/`,
    image: `${SITE_URL}/assets/img/logo-black.webp`,
    email: 'maxens.soldan@msd-media.com',
    priceRange: 'Sur devis',
    address: {
      '@type': 'PostalAddress',
      streetAddress: '6 Rue Paul Guiton',
      addressLocality: 'Annecy',
      postalCode: '74000',
      addressRegion: 'Haute-Savoie',
      addressCountry: 'FR'
    },
    geo: {
      '@type': 'GeoCoordinates',
      latitude: 45.8992,
      longitude: 6.1294
    },
    areaServed: [loc.city, 'France', 'Suisse', 'Belgique'].filter(
      (v, i, arr) => arr.indexOf(v) === i
    ),
    sameAs: [
      'https://www.linkedin.com/company/msd-media-agency/',
      'https://www.instagram.com/msdmedia.agency/',
      'https://www.facebook.com/profile.php?id=61583486653079',
      'https://fr.trustpilot.com/review/msd-media.com',
      'https://share.google/xqjORxmtKbIlxybrm',
      'https://www.sortlist.com/agency/msd-media',
      'https://lafrenchtechalpes.fr/annuaire/01a15924-cfef-7b8f-934e-6788da8a897b'
    ],
    memberOf: {
      '@type': 'Organization',
      name: 'French Tech Alpes',
      url: 'https://lafrenchtechalpes.fr/'
    },
    mainEntityOfPage: canonical
  };
}

function serviceJsonLd(canonical, title, relPath) {
  return {
    '@context': 'https://schema.org',
    '@type': 'Service',
    name: title,
    serviceType: getServiceType(relPath),
    provider: { '@id': `${SITE_URL}/#organization` },
    areaServed: [
      { '@type': 'City', name: inferLocality(relPath).city },
      { '@type': 'Country', name: inferLocality(relPath).country || 'France' }
    ],
    url: canonical
  };
}

function hasType(html, schemaType) {
  const pattern = new RegExp(`"@type"\\s*:\\s*"${schemaType}"`, 'i');
  return pattern.test(html);
}

function injectAutoSchemas(html, relPath) {
  const canonical = getCanonicalUrl(html, relPath);
  const title = getPageTitle(html, relPath);
  const shouldHaveService = SERVICE_PATH_RE.test(relPath);

  const scripts = [];

  if (!hasType(html, 'BreadcrumbList')) {
    scripts.push({ id: 'schema-breadcrumb-auto', data: breadcrumbJsonLd(canonical, title) });
  }

  if (shouldHaveService && !hasType(html, 'LocalBusiness')) {
    scripts.push({ id: 'schema-localbusiness-auto', data: localBusinessJsonLd(canonical, relPath) });
  }

  if (shouldHaveService && !hasType(html, 'Service')) {
    scripts.push({ id: 'schema-service-auto', data: serviceJsonLd(canonical, title, relPath) });
  }

  if (!scripts.length) return html;

  const tags = scripts
    .map((s) => `<script id="${s.id}" type="application/ld+json">${JSON.stringify(s.data)}</script>`)
    .join('\n');
  const block = `\n<!-- auto-schema:start -->\n${tags}\n<!-- auto-schema:end -->\n`;

  // On complète le bloc existant sans le remplacer : il peut porter la fiche de l'entité.
  if (html.includes('<!-- auto-schema:end -->')) {
    return html.replace('<!-- auto-schema:end -->', () => `${tags}\n<!-- auto-schema:end -->`);
  }

  return html.replace('</head>', () => `${block}</head>`);
}

function main() {
  const files = walkHtmlFiles(ROOT).filter((relPath) => {
    if (EXCLUDED_FILES.has(relPath)) return false;
    if (EXCLUDED_PREFIXES.some((p) => relPath.startsWith(p))) return false;
    return true;
  });

  let updated = 0;
  files.forEach((relPath) => {
    const fullPath = path.join(ROOT, relPath);
    const before = fs.readFileSync(fullPath, 'utf8');
    const after = injectAutoSchemas(before, relPath);
    if (after !== before) {
      fs.writeFileSync(fullPath, after, 'utf8');
      updated += 1;
    }
  });

  console.log(`✅ Schémas statiques patchés sur ${updated} page(s).`);
}

main();
