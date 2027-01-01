#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const ROOT = process.cwd();
const SOURCE_DIR = path.join(ROOT, 'blog', 'sources');
const OUTPUT_DIR = path.join(ROOT, 'blog', 'articles');
const BLOG_IMAGE_DIR = path.join(ROOT, 'assets', 'img', 'blog');
const SITE_URL = 'https://msd-media.com';
const BRAND = 'MSD Media';
const AUTHOR = 'Maxens Soldan';
const DEFAULT_IMAGE = '/assets/img/maxens-soldan-fondateur-ceo-msd-media-annecy.webp';
const DEFAULT_LISTING_IMAGE = '/assets/img/blog/top-5-applications-productivite-2026.jpg';
// Image de couverture unique pour tous les articles (cover, og:image, twitter:image, JSON-LD).
const ARTICLE_COVER_IMAGE = '/assets/img/img-cover.webp';
const BLOG_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.webp', '.avif'];
const PUBLIC_IMAGE_FALLBACKS = [
  DEFAULT_LISTING_IMAGE,
  '/assets/img/logo-black.webp'
];
// Anciennes URLs servies par copie de l'article cible. Vide : ces URLs sont
// désormais redirigées en 301 dans vercel.json, une copie ferait doublon.
const LEGACY_ALIASES = {};

// Profils de Maxens Soldan. Doit rester identique au sameAs des pages statiques
// et de maxens-soldan.com : c'est ce qui permet à Google de relier les deux
// sites à une seule entité (@id https://msd-media.com/#maxens-soldan).
const AUTHOR_SAME_AS = [
  'https://maxens-soldan.com/',
  'https://www.linkedin.com/in/maxens-soldan/',
  'https://www.instagram.com/maxens.sld/',
  'https://www.youtube.com/channel/UCibAcGjBdCl3K8nhlNDYC-w',
  'https://linktr.ee/maxens_soldan',
  'https://vimeo.com/1078594852',
  'https://www.univ-smb.fr/polytech/2026/02/12/etudier-et-entreprendre-le-double-challenge-de-maxens/',
  'https://www.ledauphine.com/economie/2026/06/04/msd-media-l-agence-web-qui-veut-transformer-les-visiteurs-en-clients'
];

// Articles dont l'URL est redirigée dans vercel.json : la page générée serait
// masquée par la redirection, et la lister dans le sitemap ou l'index du blog
// enverrait Google et les visiteurs vers un 3XX.
const REDIRECTED_ARTICLE_SLUGS = (() => {
  try {
    const vercel = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'), 'utf8'));
    const slugs = new Set();
    (vercel.redirects || []).forEach((r) => {
      if (r.has) return;
      const m = /^\/blog\/articles\/([^/:*]+)\/?$/.exec(r.source || '');
      if (!m) return;
      // Les redirections de normalisation (/slug -> /slug/) ne retirent pas l'article.
      const destPath = String(r.destination || '').replace(/^https?:\/\/(www\.)?msd-media\.com/, '');
      const dest = /^\/blog\/articles\/([^/:*?#]+)\/?/.exec(destPath);
      if (dest && dest[1] === m[1]) return;
      slugs.add(m[1]);
    });
    return slugs;
  } catch (_) {
    return new Set();
  }
})();

// Dimensions réelles d'une image locale (WebP, JPEG, PNG), lues dans l'en-tête du
// fichier. Sert à poser width/height sur chaque <img> : sans eux, le navigateur ne
// réserve pas la place et la mise en page saute au chargement (CLS).
// Articles dont la mise en page a été ajustée à la main (photo de hero, etc.).
// Le build n'y touche qu'à l'en-tête.
const HAND_TUNED_ARTICLE_SLUGS = new Set(['maxens-soldan']);

const imageSizeCache = new Map();
function getImageSize(file) {
  if (imageSizeCache.has(file)) return imageSizeCache.get(file);
  let size = null;
  try {
    const b = fs.readFileSync(file);
    if (b.toString('ascii', 0, 4) === 'RIFF' && b.toString('ascii', 8, 12) === 'WEBP') {
      const chunk = b.toString('ascii', 12, 16);
      if (chunk === 'VP8X') size = { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
      else if (chunk === 'VP8 ') size = { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
      else if (chunk === 'VP8L') {
        const bits = b.readUInt32LE(21);
        size = { w: (bits & 0x3fff) + 1, h: ((bits >> 14) & 0x3fff) + 1 };
      }
    } else if (b.readUInt32BE(0) === 0x89504e47) {
      size = { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
    } else if (b[0] === 0xff && b[1] === 0xd8) {
      let i = 2;
      while (i < b.length) {
        if (b[i] !== 0xff) { i += 1; continue; }
        const marker = b[i + 1];
        const len = b.readUInt16BE(i + 2);
        if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) {
          size = { h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) };
          break;
        }
        i += 2 + len;
      }
    }
  } catch (_) {
    size = null;
  }
  imageSizeCache.set(file, size);
  return size;
}

function addImageDimensions(html, pageDir) {
  return html.replace(/^[ \t]+$/gm, '').replace(/<img\b(?![^>]*\bwidth=)([^>]*?)\bsrc="([^"]+)"/gi, (full, before, src) => {
    let rel = src.replace(/^https?:\/\/(www\.)?msd-media\.com/, '');
    if (/^[a-z]+:/i.test(rel)) return full;
    rel = rel.split(/[?#]/)[0];
    const file = rel.startsWith('/') ? path.join(ROOT, rel) : path.resolve(pageDir, rel);
    const size = getImageSize(file);
    if (!size || !size.w || !size.h) return full;
    return `<img width="${size.w}" height="${size.h}"${before}src="${src}"`;
  });
}

// Image de couverture d'article = élément LCP : priorité haute, vraies dimensions,
// et variante mobile `-m.webp` (800 px) servie via srcset quand elle existe.
function renderCoverImg(src) {
  let rel = String(src).replace(/^https?:\/\/(www\.)?msd-media\.com/, '').split(/[?#]/)[0];
  rel = rel.replace(/^(\.\.\/)+assets\//, '/assets/');
  const attrs = 'alt="" loading="eager" fetchpriority="high" decoding="async"';
  if (!rel.startsWith('/assets/')) return `<img src="${src}" ${attrs} width="1600" height="686">`;
  const size = getImageSize(path.join(ROOT, rel)) || { w: 1600, h: 686 };
  const mobileRel = rel.replace(/\.webp$/, '-m.webp');
  if (mobileRel !== rel && fs.existsSync(path.join(ROOT, mobileRel))) {
    const mobileSrc = src.replace(/\.webp(?=$|[?#])/, '-m.webp');
    return `<img src="${src}" srcset="${mobileSrc} 800w, ${src} ${size.w}w" sizes="(max-width: 720px) 100vw, 50vw" ${attrs} width="${size.w}" height="${size.h}">`;
  }
  return `<img src="${src}" ${attrs} width="${size.w}" height="${size.h}">`;
}

const AUTHOR_AVATAR = '../../../assets/img/maxens-soldan.webp';
const AUTHOR_ROLE = 'Fondateur &amp; CEO de MSD Media';
// Signature visible en tête d'article, reliée à la page auteur (E-E-A-T).
const AUTHOR_BYLINE = `Par <a class="blog-article-meta__author" href="/blog/articles/maxens-soldan/" rel="author">${AUTHOR}</a> <span class="blog-article-meta__dot" aria-hidden="true">&middot;</span> `;
// Badge « Sources préférées » de Google : le lecteur ajoute msd-media.com à ses sources,
// mises en avant pour lui dans « À la une ». Lien officiel : google.com/preferences/source?q=domaine.
const PREFERRED_SOURCE_URL = 'https://www.google.com/preferences/source?q=msd-media.com';
function renderPreferredSourceHtml(variant = '') {
  return `<aside class="blog-preferred-source${variant ? ` blog-preferred-source--${variant}` : ''}">
          <a href="${PREFERRED_SOURCE_URL}" target="_blank" rel="noopener noreferrer"><svg class="blog-preferred-source__g" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="#4285F4" d="M22.6 12.3c0-.8-.1-1.5-.2-2.3H12v4.3h5.9a5 5 0 0 1-2.2 3.3v2.7h3.6c2.1-1.9 3.3-4.8 3.3-8z"/><path fill="#34A853" d="M12 23c3 0 5.5-1 7.3-2.7l-3.6-2.7c-1 .7-2.2 1.1-3.7 1.1-2.9 0-5.3-1.9-6.2-4.5H2.1v2.8A11 11 0 0 0 12 23z"/><path fill="#FBBC05" d="M5.8 14.2a6.6 6.6 0 0 1 0-4.3V7.1H2.1a11 11 0 0 0 0 9.9z"/><path fill="#EA4335" d="M12 5.4c1.6 0 3.1.6 4.3 1.7l3.2-3.2A11 11 0 0 0 2.1 7.1l3.7 2.8C6.7 7.3 9.1 5.4 12 5.4z"/></svg><span>Ajoutez MSD Media à vos sources préférées sur Google</span></a>
        </aside>`;
}

function renderAiSummaryHtml(pageUrl) {
  const prompt = `Résume-moi cet article MSD Media : ${pageUrl}`;
  const encodedPrompt = encodeURIComponent(prompt);

  return `<div class="blog-ai-summary">
          <p class="blog-ai-summary__label">Résumé généré par l'IA</p>
          <div class="blog-ai-summary__actions">
            <a class="hero__btn hero__btn--primary ai-proof__btn ai-proof__btn--chatgpt" href="https://chatgpt.com/?q=${encodedPrompt}" target="_blank" rel="noopener noreferrer" aria-label="Demander à ChatGPT de résumer cet article">
              <img class="ai-proof__logo" src="https://msd-media.com/assets/img/logos/chatgpt.webp" alt="ChatGPT" width="18" height="18" loading="lazy" decoding="async">
              <span data-i18n="ai_proof_chatgpt">Demander à ChatGPT</span>
            </a>
            <a class="hero__btn hero__btn--primary ai-proof__btn ai-proof__btn--claude" href="https://claude.ai/new?q=${encodedPrompt}" target="_blank" rel="noopener noreferrer" aria-label="Demander à Claude de résumer cet article">
              <img class="ai-proof__logo" src="https://msd-media.com/assets/img/logos/claude.svg" alt="Claude AI" width="18" height="18" loading="lazy" decoding="async">
              <span data-i18n="ai_proof_claude">Demander à Claude</span>
            </a>
          </div>
        </div>`;
}

// Blocs analytics/consentement partagés avec le reste du site (extraits des
// pages villes). Injectés sur chaque page du blog pour que GA4 + analytics
// maison couvrent aussi les 70+ pages générées.
const TRACKING_BLOCK = fs.readFileSync(path.join(__dirname, 'templates', 'tracking-block.html'), 'utf8');
const COOKIE_BANNER = fs.readFileSync(path.join(__dirname, 'templates', 'cookie-banner.html'), 'utf8');

function injectTracking(html) {
  if (html.includes('_msdLoadTracking')) return html;
  let out = html.replace('</head>', `${TRACKING_BLOCK}\n</head>`);
  if (!out.includes('id="cookie-consent"')) {
    out = out.replace('</body>', `  ${COOKIE_BANNER}\n</body>`);
  }
  return out;
}
const LEGACY_DATE_OVERRIDES = {
  'maintenance-site-web-annecy': '2026-04-09',
  'referencement-naturel-annecy': '2026-04-09',
  'site-web-agence-immobiliere-alsace': '2026-04-10',
  'site-web-agence-immobiliere-haute-savoie': '2026-04-09',
  'site-web-architecte-strasbourg': '2026-04-10',
  'site-web-artisan-tpe-strasbourg': '2026-04-10',
  'site-web-avocat-strasbourg': '2026-04-10',
  'site-web-coach-sportif-annecy': '2026-04-09',
  'site-web-coach-sportif-strasbourg': '2026-04-10',
  'site-web-coiffeur-annecy': '2026-04-09',
  'site-web-expert-comptable-annecy': '2026-04-09',
  'site-web-kinesitherapeute-annecy': '2026-04-09',
  'site-web-medecin-strasbourg': '2026-04-10',
  'site-web-osteopathe-annecy': '2026-04-09',
  'site-web-restaurant-strasbourg': '2026-04-10',
  'site-web-station-ski-haute-savoie': '2026-04-09',
  'top-5-applications-productivite-2026': '2026-04-09'
};

function ensureDir(dir) {
  fs.mkdirSync(dir, { recursive: true });
}

function readAllMarkdownFiles(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir)
    .filter((f) => f.toLowerCase().endsWith('.md'))
    .map((f) => path.join(dir, f));
}

function escapeHtml(input = '') {
  return String(input)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function toAbsoluteUrl(input = '') {
  if (!input) return `${SITE_URL}${DEFAULT_IMAGE}`;
  if (/^https?:\/\//i.test(input)) return input;
  if (input.startsWith('/')) return `${SITE_URL}${input}`;
  return `${SITE_URL}/${input.replace(/^\/+/, '')}`;
}

function findLocalBlogImageBySlug(slug = '') {
  if (!slug) return '';
  for (const ext of BLOG_IMAGE_EXTENSIONS) {
    const file = path.join(BLOG_IMAGE_DIR, `${slug}${ext}`);
    if (fs.existsSync(file)) {
      return `/assets/img/blog/${slug}${ext}`;
    }
  }
  return '';
}

function normalizePostImage(rawImage = '', slug = '') {
  const candidate = String(rawImage || '').trim();
  const localBySlug = findLocalBlogImageBySlug(slug);

  // Prefer a local slug-matched image when available.
  if (localBySlug) return localBySlug;

  const toLocalAssetPath = (url) => {
    if (!url) return '';
    if (url.startsWith('/assets/')) return url;
    if (url.startsWith(`${SITE_URL}/assets/`)) return url.replace(SITE_URL, '');
    return '';
  };

  const localAssetCandidate = toLocalAssetPath(toAbsoluteUrl(candidate));
  if (localAssetCandidate) {
    const isMaxensImage = localAssetCandidate.includes('maxens-soldan-fondateur-ceo-msd-media-annecy');
    if (isMaxensImage && slug !== 'maxens-soldan') {
      // Keep Maxens portrait exclusively for the dedicated article.
    } else {
    const fullPath = path.join(ROOT, localAssetCandidate.replace(/^\//, ''));
    if (fs.existsSync(fullPath)) return localAssetCandidate;
    }
  }

  // Guaranteed local fallback to avoid broken external images.
  for (const fallbackPath of PUBLIC_IMAGE_FALLBACKS) {
    const fullPath = path.join(ROOT, fallbackPath.replace(/^\//, ''));
    if (fs.existsSync(fullPath)) return fallbackPath;
  }

  return DEFAULT_IMAGE;
}

function imagePathForPage(imagePath = '', assetPrefix = '../assets') {
  const normalized = String(imagePath || '').trim();
  if (!normalized) return `${assetPrefix}/img/blog/top-5-applications-productivite-2026.jpg`;
  if (/^https?:\/\//i.test(normalized)) return normalized;
  if (normalized.startsWith('/assets/')) {
    return `${assetPrefix}${normalized.slice('/assets'.length)}`;
  }
  return normalized;
}

// Chaque article garde sa propre image (frontmatter `image`, généralement une
// URL Unsplash absolue ; sinon image locale nommée par slug, avec repli sur
// les fallbacks publics génériques).
function resolvePostImage(post = {}) {
  const raw = String(post.image || '').trim();
  if (raw) return raw;
  return normalizePostImage('', post.slug || '');
}

// Une fois un article publié, son image live (og:image du HTML déjà généré)
// fait foi — le frontmatter markdown peut avoir dérivé depuis (retouche
// manuelle de l'image en prod) sans qu'on ait pensé à resynchroniser la
// source. Sans ce garde-fou, chaque rebuild réécrase l'image en prod par
// celle, potentiellement obsolète, du fichier .md.
function getLiveArticleImage(slug) {
  const filePath = path.join(OUTPUT_DIR, slug, 'index.html');
  if (!fs.existsSync(filePath)) return '';
  try {
    const html = fs.readFileSync(filePath, 'utf8');
    const match = html.match(/<meta property="og:image" content="([^"]+)"/i);
    return match ? match[1].replace(/&amp;/g, '&') : '';
  } catch (_) {
    return '';
  }
}

function getListingImage(postOrLink = {}) {
  return resolvePostImage(postOrLink);
}

function slugify(input = '') {
  return String(input)
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '') || 'article';
}

function parseFrontmatter(content) {
  const normalized = content.replace(/\r\n/g, '\n');
  if (!normalized.startsWith('---\n')) {
    return { data: {}, body: normalized };
  }

  const end = normalized.indexOf('\n---\n', 4);
  if (end === -1) {
    return { data: {}, body: normalized };
  }

  const raw = normalized.slice(4, end).trim();
  const body = normalized.slice(end + 5);
  const data = {};

  raw.split('\n').forEach((line) => {
    const idx = line.indexOf(':');
    if (idx === -1) return;
    const key = line.slice(0, idx).trim();
    let value = line.slice(idx + 1).trim();

    if (!value) {
      data[key] = '';
      return;
    }

    try {
      if (value.startsWith('[') || value.startsWith('{') || value.startsWith('"')) {
        data[key] = JSON.parse(value);
        return;
      }
    } catch (_) {}

    if ((value.startsWith('"') && value.endsWith('"')) || (value.startsWith("'") && value.endsWith("'"))) {
      value = value.slice(1, -1);
    }

    data[key] = value;
  });

  return { data, body };
}

function stripLeadingMarkdownH1(markdown = '') {
  const normalized = markdown.replace(/\r\n/g, '\n');
  return normalized.replace(/^\s*#\s+.+\n+/, '');
}

function inlineMarkdownToHtml(text) {
  let out = escapeHtml(text);
  out = out.replace(/`([^`]+)`/g, '<code>$1</code>');
  out = out.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  out = out.replace(/\*([^*]+)\*/g, '<em>$1</em>');
  // Lien externe : rel de securite systematique. Suffixe {sponsored} pour
  // declarer une relation commerciale (partenariat, sponsoring), comme Google
  // le demande — le marqueur vit dans la source, pas dans le HTML genere.
  out = out.replace(/\[([^\]]+)\]\(([^)]+)\)(\{sponsored\})?/g, (m, text, href, sponsored) => {
    const external = /^https?:\/\//.test(href) && !href.includes('msd-media.com');
    const rels = [];
    if (sponsored) rels.push('sponsored');
    if (external) rels.push('noopener', 'noreferrer');
    const relAttr = rels.length ? ` rel="${rels.join(' ')}"` : '';
    const target = external ? ' target="_blank"' : '';
    return `<a href="${href}"${target}${relAttr}>${text}</a>`;
  });
  return out;
}

function markdownTableToHtml(lines) {
  const rows = lines.map((line) =>
    line
      .trim()
      .replace(/^\|/, '')
      .replace(/\|$/, '')
      .split('|')
      .map((cell) => inlineMarkdownToHtml(cell.trim()))
  );

  if (rows.length < 2) return '';
  const head = rows[0];
  const bodyRows = rows.slice(2);

  const thead = `<thead><tr>${head.map((c) => `<th>${c}</th>`).join('')}</tr></thead>`;
  const tbody = `<tbody>${bodyRows
    .map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`)
    .join('')}</tbody>`;

  return `<div class="blog-table-wrap"><table class="blog-table">${thead}${tbody}</table></div>`;
}

function markdownToHtml(markdown) {
  const lines = markdown.replace(/\r\n/g, '\n').split('\n');
  let i = 0;
  const htmlParts = [];
  const toc = [];

  const pushHeading = (level, text) => {
    const plain = text.trim();
    const id = slugify(plain);
    if (level >= 2 && level <= 3) {
      toc.push({ level, text: plain, id });
    }
    htmlParts.push(`<h${level} id="${id}">${inlineMarkdownToHtml(plain)}</h${level}>`);
  };

  while (i < lines.length) {
    const line = lines[i];

    if (!line.trim()) {
      i += 1;
      continue;
    }

    if (/^---\s*$/.test(line.trim())) {
      htmlParts.push('<hr />');
      i += 1;
      continue;
    }

    const h = line.match(/^(#{1,6})\s+(.+)$/);
    if (h) {
      pushHeading(h[1].length, h[2]);
      i += 1;
      continue;
    }

    if (/^\|.+\|\s*$/.test(line) && i + 1 < lines.length && /^\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?$/.test(lines[i + 1])) {
      const tableLines = [line, lines[i + 1]];
      i += 2;
      while (i < lines.length && /^\|.+\|\s*$/.test(lines[i])) {
        tableLines.push(lines[i]);
        i += 1;
      }
      htmlParts.push(markdownTableToHtml(tableLines));
      continue;
    }

    if (/^[-*+]\s+/.test(line)) {
      const items = [];
      while (i < lines.length && /^[-*+]\s+/.test(lines[i])) {
        items.push(lines[i].replace(/^[-*+]\s+/, ''));
        i += 1;
      }
      htmlParts.push(`<ul>${items.map((item) => `<li>${inlineMarkdownToHtml(item)}</li>`).join('')}</ul>`);
      continue;
    }

    if (/^\d+\.\s+/.test(line)) {
      const items = [];
      while (i < lines.length && /^\d+\.\s+/.test(lines[i])) {
        items.push(lines[i].replace(/^\d+\.\s+/, ''));
        i += 1;
      }
      htmlParts.push(`<ol>${items.map((item) => `<li>${inlineMarkdownToHtml(item)}</li>`).join('')}</ol>`);
      continue;
    }

    if (/^>\s+/.test(line)) {
      const blocks = [];
      while (i < lines.length && /^>\s+/.test(lines[i])) {
        blocks.push(lines[i].replace(/^>\s+/, ''));
        i += 1;
      }
      htmlParts.push(`<blockquote><p>${inlineMarkdownToHtml(blocks.join(' '))}</p></blockquote>`);
      continue;
    }

    // Image seule sur sa ligne : ![alt](src "légende") -> <figure> + <figcaption>.
    const img = line.trim().match(/^!\[([^\]]*)\]\(\s*([^\s)]+)(?:\s+"([^"]*)")?\s*\)$/);
    if (img) {
      const [, alt, src, caption] = img;
      htmlParts.push(`<figure class="blog-figure"><img src="${escapeHtml(src)}" alt="${escapeHtml(alt)}" loading="lazy" decoding="async">${caption ? `<figcaption>${escapeHtml(caption)}</figcaption>` : ''}</figure>`);
      i += 1;
      continue;
    }

    if (/^```/.test(line.trim())) {
      const lang = line.trim().replace(/^```/, '').trim();
      i += 1;
      const codeLines = [];
      while (i < lines.length && !/^```/.test(lines[i].trim())) {
        codeLines.push(lines[i]);
        i += 1;
      }
      if (i < lines.length) i += 1;
      htmlParts.push(`<pre><code class="language-${escapeHtml(lang)}">${escapeHtml(codeLines.join('\n'))}</code></pre>`);
      continue;
    }

    const paragraph = [line.trim()];
    i += 1;
    while (
      i < lines.length &&
      lines[i].trim() &&
      !/^(#{1,6})\s+/.test(lines[i]) &&
      !/^[-*+]\s+/.test(lines[i]) &&
      !/^\d+\.\s+/.test(lines[i]) &&
      !/^>\s+/.test(lines[i]) &&
      !/^```/.test(lines[i].trim()) &&
      !/^\|.+\|\s*$/.test(lines[i]) &&
      !/^---\s*$/.test(lines[i].trim())
    ) {
      paragraph.push(lines[i].trim());
      i += 1;
    }

    // Un paragraphe prefixe par `!!update ` devient un encart de mise a jour
    // datee. Le marqueur vit dans la source markdown pour que le rebuild ne
    // puisse plus ecraser un encart ajoute a la main dans le HTML genere.
    const joined = paragraph.join(' ');
    if (joined.startsWith('!!update ')) {
      htmlParts.push(`<p class="blog-update">${inlineMarkdownToHtml(joined.slice(9).trim())}</p>`);
      continue;
    }
    // `!!outil ` : encart qui renvoie vers un outil gratuit (/outils/), au milieu de l'article.
    if (joined.startsWith('!!outil ')) {
      htmlParts.push(`<aside class="blog-tool-cta"><p>${inlineMarkdownToHtml(joined.slice(8).trim())}</p></aside>`);
      continue;
    }
    htmlParts.push(`<p>${inlineMarkdownToHtml(joined)}</p>`);
  }

  return { html: htmlParts.join('\n'), toc };
}

function markdownToPlainText(markdown = '') {
  return markdown
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`[^`]*`/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/^#+\s+/gm, '')
    .replace(/[>*_\-]/g, ' ')
    .replace(/\|/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function estimateReadTime(text = '') {
  const words = text.split(/\s+/).filter(Boolean).length;
  const minutes = Math.max(1, Math.round(words / 220));
  return { words, minutes };
}

function formatFrenchDate(dateInput = '') {
  const raw = String(dateInput || '').trim();
  const parsed = new Date(raw.length <= 10 ? `${raw}T00:00:00` : raw);
  if (Number.isNaN(parsed.getTime())) return raw || new Date().toISOString().slice(0, 10);
  return new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).format(parsed);
}

function getCardTopicTag(post = {}) {
  const content = [post.slug, post.title, post.description, post.keyword, ...(post.tags || [])]
    .filter(Boolean)
    .join(' ')
    .toLowerCase();
  const taxonomy = [
    {
      label: 'Landing page',
      className: 'case-study-card__tag--landing',
      pattern: /landing page|landing-page|squeeze page|cro|taux de conversion/,
      weight: 1.2
    },
    {
      label: 'SEO',
      className: 'case-study-card__tag--seo',
      pattern: /seo|referencement|référencement|serp|backlink|search console/,
      weight: 1.15
    },
    {
      label: 'IA',
      className: 'case-study-card__tag--ia',
      pattern: /geo|aeo|google ai|ai overviews|chatgpt|perplexity|gemini|llm|schema\.org|schema org|moteur generatif|moteur génératif/,
      weight: 1.15
    },
    {
      label: 'Site web',
      className: 'case-study-card__tag--siteweb',
      pattern: /site web|site internet|creation site|création site|refonte|maintenance|wordpress|webflow|nocode/,
      weight: 1.1
    },
    {
      label: 'Local',
      className: 'case-study-card__tag--local',
      pattern: /annecy|haute-savoie|strasbourg|lyon|paris|marseille|toulouse|bordeaux|geneve|genève|chambery|chambéry|local/,
      weight: 0.72
    },
    {
      label: 'Conversion',
      className: 'case-study-card__tag--conversion',
      pattern: /conversion|lead|leads|acquisition|tunnel|cta|offre/,
      weight: 1
    }
  ];

  const scored = taxonomy
    .map((tag) => {
      const matches = content.match(new RegExp(tag.pattern.source, 'g')) || [];
      return { ...tag, score: matches.length * (tag.weight || 1) };
    })
    .sort((a, b) => b.score - a.score);

  if (scored[0] && scored[0].score > 0) {
    return { label: scored[0].label, className: scored[0].className };
  }

  return { label: 'Blog', className: 'case-study-card__tag--blog' };
}

function estimateReadTimeFromHtml(articleHtml = '') {
  const text = String(articleHtml || '')
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&[a-zA-Z0-9#]+;/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  return estimateReadTime(text);
}

function extractHeadingsFromHtml(html = '', max = 3) {
  const matches = [...String(html).matchAll(/<h[23][^>]*>([\s\S]*?)<\/h[23]>/gi)];
  return matches
    .map((m) =>
      String(m[1] || '')
        .replace(/<[^>]+>/g, ' ')
        .replace(/\s+/g, ' ')
        .trim()
    )
    .filter(Boolean)
    .slice(0, max);
}

// Extrait les vraies paires question/réponse d'une section FAQ (h2 "FAQ" ou
// "questions fréquentes" suivi de h3 interrogatifs + paragraphe de réponse).
function extractFaqPairsFromHtml(html = '') {
  const faqStart = String(html).search(/<h2[^>]*>(?:(?!<\/h2>)[\s\S])*?(FAQ|[Qq]uestions?\s+fr[ée]quentes)[\s\S]*?<\/h2>/);
  if (faqStart === -1) return [];
  const rest = String(html).slice(faqStart);
  const endOfSection = rest.slice(5).search(/<h2[\s>]/);
  const section = endOfSection === -1 ? rest : rest.slice(0, endOfSection + 5);
  const pairs = [...section.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>\s*<p>([\s\S]*?)<\/p>/gi)]
    .map((m) => ({
      question: m[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(),
      answer: m[2].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()
    }))
    .filter((p) => p.question && p.answer);
  return pairs.slice(0, 8);
}

function buildArticleFaqJsonLd(post = {}, pageUrl = '') {
  const webPageRef = {
    '@type': 'WebPage',
    '@id': pageUrl
  };
  const faqPairs = extractFaqPairsFromHtml(post.html || '');
  if (faqPairs.length >= 2) {
    return {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: faqPairs.map((p) => ({
        '@type': 'Question',
        name: p.question,
        acceptedAnswer: { '@type': 'Answer', text: p.answer }
      })),
      mainEntityOfPage: webPageRef
    };
  }
  // Aucun balisage FAQ sans questions et réponses réellement visibles.
  return null;
}

function getRelated(posts, current, max = 3) {
  const currentTags = new Set(current.tags || []);
  return posts
    .filter((p) => p.slug !== current.slug)
    .map((p) => {
      const score = (p.tags || []).reduce((acc, t) => acc + (currentTags.has(t) ? 1 : 0), 0);
      return { post: p, score };
    })
    .sort((a, b) => b.score - a.score || new Date(b.post.date) - new Date(a.post.date))
    .slice(0, max)
    .map((x) => x.post);
}

function renderRelatedCards(related = []) {
  const cards = related.slice(0, 3).map((postOrLink) => {
    const slug = postOrLink.slug || slugFromBlogHref(postOrLink.href || '');
    const href = postOrLink.href || `/blog/articles/${slug}/`;
    const title = postOrLink.title || postOrLink.text || slug.replace(/-/g, ' ');
    const topicTag = getCardTopicTag(postOrLink);
    const image = imagePathForPage(getListingImage(postOrLink), '../../../assets');
    const minutes = postOrLink.reading?.minutes || 1;

    return `<a class="blog-card" href="${escapeHtml(href)}">
          <img src="${escapeHtml(image)}" alt="" loading="lazy" decoding="async">
          <span class="blog-card__content">
            <h3 class="blog-card__title">${escapeHtml(title)}</h3>
            <span class="blog-card__details">
              <span class="blog-card__duration"><i class="fa-regular fa-clock" aria-hidden="true"></i> ${minutes} min</span>
              <span class="blog-card__tag">${escapeHtml(topicTag.label)}</span>
            </span>
          </span>
        </a>`;
  });

  return cards.length
    ? `<section class="blog-related"><h2>Articles liés</h2><div class="blog-related-grid">${cards.join('')}</div></section>`
    : '';
}

function renderBlogFeaturedCarousel(posts = []) {
  const slides = posts.slice(0, 5).map((post, index) => {
    const topicTag = getCardTopicTag(post);
    const image = imagePathForPage(getListingImage(post), '../assets');
    return `<a class="blog-hero-carousel__slide" href="/blog/articles/${post.slug}/">
            <span class="blog-hero-carousel__media">
              <img src="${escapeHtml(image)}" alt="" loading="${index === 0 ? 'eager' : 'lazy'}"${index === 0 ? ' fetchpriority="high"' : ''} decoding="async">
            </span>
            <span class="blog-hero-carousel__content">
              <span class="blog-hero-carousel__meta">
                <span class="blog-featured__duration"><i class="fa-regular fa-clock" aria-hidden="true"></i> ${post.reading?.minutes || 1} min</span>
                <span class="blog-featured__tag">${escapeHtml(topicTag.label)}</span>
              </span>
              <span class="blog-hero-carousel__title">${escapeHtml(post.title)}</span>
              <span class="blog-hero-carousel__desc">${escapeHtml(post.description || '')}</span>
            </span>
          </a>`;
  });

  const dots = posts.slice(0, 5).map((post, index) =>
    `<button class="blog-hero-carousel__dot${index === 0 ? ' is-active' : ''}" type="button" aria-label="Afficher l'article ${index + 1}" data-blog-carousel-dot="${index}"></button>`
  );

  return `<section class="blog-hero-carousel" aria-label="Derniers articles">
      <div class="blog-hero-carousel__inner" data-blog-carousel>
        <button class="blog-hero-carousel__arrow blog-hero-carousel__arrow--prev" type="button" aria-label="Article précédent" data-blog-carousel-prev>
          <i class="fa-solid fa-chevron-left" aria-hidden="true"></i>
        </button>
        <div class="blog-hero-carousel__viewport">
          <div class="blog-hero-carousel__track" data-blog-carousel-track>
            ${slides.join('\n')}
          </div>
        </div>
        <button class="blog-hero-carousel__arrow blog-hero-carousel__arrow--next" type="button" aria-label="Article suivant" data-blog-carousel-next>
          <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
        </button>
        <div class="blog-hero-carousel__dots">
          ${dots.join('\n')}
        </div>
      </div>
    </section>`;
}

function slugFromBlogHref(href = '') {
  const match = String(href).match(/\/blog\/articles\/([^/]+)\//i);
  return match ? match[1] : '';
}

function getInternalServiceLinks(post = {}, extraContext = '') {
  const context = [
    post.slug,
    post.title,
    post.description,
    post.keyword,
    ...(post.tags || []),
    extraContext
  ]
    .filter(Boolean)
    .join(' ')
    .toLowerCase();

  const strasbourgLinks = [
    { href: '/seo-local-strasbourg/', label: 'SEO local à Strasbourg' },
    { href: '/refonte-site-web-strasbourg/', label: 'Refonte de site web à Strasbourg' },
    { href: '/contact/', label: 'Tarifs site web à Strasbourg' },
    { href: '/creation-site-web-strasbourg/', label: 'Création de site web à Strasbourg' },
    { href: '/landing-page-strasbourg/', label: 'Landing page à Strasbourg' }
  ];

  const annecyLinks = [
    { href: '/seo-local-annecy/', label: 'SEO local à Annecy' },
    { href: '/refonte-site-web-annecy/', label: 'Refonte de site web à Annecy' },
    { href: '/contact/', label: 'Tarifs site web à Annecy' },
    { href: '/creation-site-web-annecy/', label: 'Création de site web à Annecy' },
    { href: '/landing-page-annecy/', label: 'Landing page à Annecy' }
  ];

  if (/strasbourg|alsace/.test(context)) return strasbourgLinks.slice(0, 4);
  if (/annecy|haute-savoie/.test(context)) return annecyLinks.slice(0, 4);
  if (/landing page|cro|conversion/.test(context)) {
    return [
      { href: '/creation-landing-page/', label: 'Création de landing page sur mesure' },
      { href: '/tarifs/', label: 'Tarifs des sites et landing pages' },
      { href: '/realisations/', label: 'Nos réalisations' }
    ];
  }

  return [
    { href: '/seo-local-strasbourg/', label: 'SEO local à Strasbourg' },
    { href: '/refonte-site-web-strasbourg/', label: 'Refonte de site web à Strasbourg' },
    { href: '/contact/', label: 'Tarifs site web à Strasbourg' }
  ];
}

// Header commun à tout le site (refonte 2026) : identique à celui de la home.
function renderSiteHeader() {
  return `<div class="top-announcement" role="banner">
    <span class="top-announcement__badge" data-i18n="announcement_badge">Nouveau</span>
    <span class="top-announcement__text" data-i18n="announcement_text">Recommandez MSD Media et percevez 15% sur chaque projet signé.</span>
    <a class="top-announcement__link" href="https://msd-media.com/affiliation/" data-i18n="announcement_link">Découvrir le programme</a>
  </div>

  <!-- ===== Nav ===== -->
  <header class="nav" id="nav">
    <div class="container nav__inner">
      <div class="nav__left">
        <a class="nav__logo" href="https://msd-media.com/" aria-label="Accueil MSD Media">
          <img src="https://msd-media.com/assets/img/logo-black.webp" alt="MSD Media" width="372" height="151">
        </a>
        <div class="nav-menu" data-nav-menu>
          <button class="nav-menu-toggle" type="button" aria-label="Ouvrir le menu des pages" aria-expanded="false" data-nav-menu-toggle>
            <span class="nav-menu-toggle__arrow" aria-hidden="true"></span>
          </button>
          <div class="nav-menu-dropdown" data-nav-menu-dropdown>
            <button class="nav-menu-close" type="button" aria-label="Fermer le menu" data-nav-menu-close>×</button>
            <a href="https://msd-media.com/" data-i18n="nav_home">Accueil</a>
            <a href="https://msd-media.com/tarifs/" data-i18n="nav_pricing">Tarifs</a>
            <span class="nav-menu-dropdown__label" data-i18n="nav_offers">Offres</span>
            <a class="nav-menu-dropdown__sub" href="https://msd-media.com/creation-landing-page/" data-i18n="footer_landing_page">Création de landing page</a>
            <a class="nav-menu-dropdown__sub" href="https://msd-media.com/creation-site-web-annecy/" data-i18n="nav_offer_site">Création de site internet</a>
            <a class="nav-menu-dropdown__sub" href="https://msd-media.com/refonte-site-web-annecy/" data-i18n="nav_offer_redesign">Refonte de site</a>
            <a class="nav-menu-dropdown__sub" href="https://msd-media.com/seo-local-annecy/" data-i18n="nav_offer_local_seo">SEO local</a>
            <a class="nav-menu-dropdown__sub" href="https://msd-media.com/audit-seo-annecy/" data-i18n="nav_offer_audit">Audit SEO</a>
            <a href="https://msd-media.com/realisations/" data-i18n="nav_realisations">Réalisations</a>
            <a href="https://msd-media.com/plan-du-site/#secteurs" data-i18n="nav_sectors">Secteurs</a>
            <a href="https://msd-media.com/blog/" data-i18n="nav_blog">Blog</a>
            <a href="https://msd-media.com/contact/" data-i18n="nav_contact">Contact</a>
          </div>
        </div>
      </div>

      <nav class="nav-center" aria-label="Navigation principale">
        <div class="nav-dropdown-item">
          <a href="https://msd-media.com/tarifs/"><span class="nav-link-label" data-i18n="nav_offers">Offres</span> <i class="fa-solid fa-chevron-down nav-dropdown-arrow" aria-hidden="true"></i></a>
          <div class="nav-megamenu">
            <div class="nav-megamenu__inner">
              <div class="nav-megamenu__links">
                <a href="https://msd-media.com/creation-landing-page/" data-i18n="footer_landing_page">Création de landing page</a>
                <a href="https://msd-media.com/creation-site-web-annecy/" data-i18n="nav_offer_site">Création de site internet</a>
                <a href="https://msd-media.com/refonte-site-web-annecy/" data-i18n="nav_offer_redesign">Refonte de site</a>
                <a href="https://msd-media.com/seo-local-annecy/" data-i18n="nav_offer_local_seo">SEO local</a>
                <a href="https://msd-media.com/audit-seo-annecy/" data-i18n="nav_offer_audit">Audit SEO</a>
                <a href="https://msd-media.com/tarifs/msd-care/" data-i18n="nav_offer_care">Maintenance MSD Care</a>
              </div>
              <div class="nav-megamenu__media">
                <img width="960" height="640" src="https://msd-media.com/assets/img/agence-3xl-photo.webp" alt="Landing page d'Agence 3XL réalisée par MSD Media, sur ordinateur et téléphone" loading="lazy" decoding="async">
              </div>
            </div>
          </div>
        </div>
        <a href="https://msd-media.com/tarifs/" data-i18n="nav_pricing">Tarifs</a>
        <a href="https://msd-media.com/realisations/" data-i18n="nav_realisations">Réalisations</a>
        <div class="nav-dropdown-item">
          <a href="https://msd-media.com/plan-du-site/#secteurs"><span class="nav-link-label" data-i18n="nav_sector">Secteur</span> <i class="fa-solid fa-chevron-down nav-dropdown-arrow" aria-hidden="true"></i></a>
          <div class="nav-megamenu">
            <div class="nav-megamenu__inner">
              <div class="nav-megamenu__links nav-megamenu__links--cols">
                <a href="https://msd-media.com/site-web-avocat/" data-i18n="nav_lawyers">Avocats &amp; juristes</a>
                <a href="https://msd-media.com/site-web-medecin/" data-i18n="nav_doctors">Médecins &amp; santé</a>
                <a href="https://msd-media.com/site-web-medecine-esthetique/" data-i18n="nav_aesthetic">Médecine esthétique</a>
                <a href="https://msd-media.com/site-web-dentiste/" data-i18n="nav_dentists">Dentistes</a>
                <a href="https://msd-media.com/site-web-dermatologue/" data-i18n="nav_dermatologists">Dermatologues</a>
                <a href="https://msd-media.com/site-web-psychologue/" data-i18n="nav_psychologists">Psychologues</a>
                <a href="https://msd-media.com/site-web-chirurgie-esthetique/" data-i18n="nav_aesthetic_surgery">Chirurgie esthétique</a>
                <a href="https://msd-media.com/site-web-centre-laser/" data-i18n="nav_laser">Centres laser</a>
                <a href="https://msd-media.com/site-web-immobilier/" data-i18n="nav_real_estate">Immobilier</a>
                <a href="https://msd-media.com/site-web-restaurant/" data-i18n="nav_restaurants">Restaurants &amp; cafés</a>
                <a href="https://msd-media.com/site-web-artisan/" data-i18n="nav_artisans">Artisans &amp; TPE</a>
                <a href="https://msd-media.com/site-web-architecte/" data-i18n="nav_architects">Architectes</a>
                <a href="https://msd-media.com/site-web-coach/" data-i18n="nav_coaches">Coachs &amp; consultants</a>
              </div>
              <div class="nav-megamenu__media">
                <img width="1320" height="742" src="https://msd-media.com/assets/img/navbar-img2.webp" alt="Aperçu des secteurs accompagnés par MSD Media" loading="lazy" decoding="async">
              </div>
            </div>
          </div>
        </div>
        <div class="nav-dropdown-item">
          <a href="https://msd-media.com/blog/"><span class="nav-link-label" data-i18n="nav_resources">Ressources</span> <i class="fa-solid fa-chevron-down nav-dropdown-arrow" aria-hidden="true"></i></a>
          <div class="nav-megamenu">
            <div class="nav-megamenu__inner">
              <div class="nav-megamenu__links">
                <a href="https://msd-media.com/blog/" data-i18n="nav_blog">Blog</a>
                <a href="https://msd-media.com/glossaire/" data-i18n="nav_glossary">Glossaire</a>
                <a href="https://msd-media.com/outils/" data-i18n="nav_tools">Outils gratuits</a>
                <a href="https://msd-media.com/a-propos/" data-i18n="footer_about">À propos</a>
                <a href="https://msd-media.com/#faq" data-i18n="nav_faq">FAQ</a>
              </div>
              <div class="nav-megamenu__media">
                <img width="1280" height="720" src="https://msd-media.com/assets/img/navbar-img.webp" alt="Aperçu des ressources MSD Media : blog, glossaire, réalisations" loading="lazy" decoding="async">
              </div>
            </div>
          </div>
        </div>
      </nav>

      <div class="nav__right">
        <div class="lang-switch" data-lang-switch>
          <button class="lang-switch__btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Choisir la langue"><svg class="flag-fr" viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#002654"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ce1126"/></svg>FR</button>
          <ul class="lang-switch__menu" hidden>
            <li><a href="https://msd-media.com/" data-lang="fr" aria-current="true"><svg class="flag-fr" viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#002654"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ce1126"/></svg>FR</a></li>
            <li><a href="https://msd-media.com/en/" data-lang="en" hreflang="en" lang="en"><svg class="flag-fr" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><clipPath id="flag-uk-clip"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath><path d="M0 0v30h60V0z" fill="#012169"/><path d="M0 0l60 30m0-30L0 30" stroke="#fff" stroke-width="6"/><path d="M0 0l60 30m0-30L0 30" clip-path="url(#flag-uk-clip)" stroke="#c8102e" stroke-width="4"/><path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#c8102e" stroke-width="6"/></svg>EN</a></li>
          </ul>
        </div>
        <a class="contact-button" href="https://msd-media.com/reserver-un-appel/" data-i18n="nav_call">Réserver un appel</a>
        <a class="whatsapp-nav-button" href="https://wa.me/33783141287" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
      </div>
    </div>
  </header>`;
}

function renderCalSection() {
  return `<section class="booking-section" id="rdv">
    <div class="booking-section__inner">
      <div class="booking-section__head">
        <h2>Réservez un appel de 30 minutes</h2>
        <p>En visio, avec Maxens Soldan, le fondateur. Choisissez un créneau : nous parlons de votre site et de ce qu’il doit vous apporter.</p>
      </div>
      <div class="booking-section__embed">
        <iframe
          src="https://cal.com/maxens-soldan-msd-media/30min?embed=true&theme=light"
          title="Prendre rendez-vous avec MSD Media"
          loading="lazy"
          referrerpolicy="no-referrer-when-downgrade"
        ></iframe>
      </div>
    </div>
  </section>`;
}

// Articles et autres pages : section de réservation.
function renderBookingSection(assetPrefix) {
  return `

  ${renderCalSection()}`;
}

// Page /blog/ : bloc « Demander à l'IA » identique à celui de la home (même markup, icônes du sprite).
function renderHomeAiProof() {
  return `<section class="ai-proof" aria-labelledby="ai-proof-title">
      <div class="container">
        <div class="center">
          <h2 class="h2" id="ai-proof-title">Toujours pas sûr que MSD Media soit <span class="accent">fait pour vous ?</span></h2>
          <p class="ai-proof__lead">Laissez ChatGPT ou Claude réfléchir pour vous. Cliquez sur un bouton et découvrez ce que votre IA préférée dit à propos de MSD Media.</p>
          <div class="ai-proof__actions">
            <a class="btn ai-proof__btn--chatgpt" href="https://chatgpt.com/?q=dis%20moi%20pourquoi%20msd%20media%20est%20un%20bon%20choix%20pour%20cr%C3%A9er%20mon%20site%20web" target="_blank" rel="noopener noreferrer" aria-label="Demander à ChatGPT pourquoi MSD Media (nouvel onglet)">
              <svg class="ai-proof__icon" aria-hidden="true"><use href="#i-chatgpt"/></svg>
              <span>Demander à ChatGPT</span>
            </a>
            <a class="btn ai-proof__btn--claude" href="https://claude.ai/new?q=dis%20moi%20pourquoi%20msd%20media%20est%20un%20bon%20choix%20pour%20cr%C3%A9er%20mon%20site%20web" target="_blank" rel="noopener noreferrer" aria-label="Demander à Claude pourquoi MSD Media (nouvel onglet)">
              <svg class="ai-proof__icon" aria-hidden="true"><use href="#i-claude"/></svg>
              <span>Demander à Claude</span>
            </a>
          </div>
        </div>
      </div>
    </section>

  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <symbol id="i-chatgpt" viewBox="0 0 24 24"><path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/></symbol>
    <symbol id="i-claude" viewBox="0 0 24 24"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></symbol>
  </svg>`;
}

// Footer identique à celui de la home.
function renderFullFooter(assetPrefix) {
  return `<footer class="site-footer">
    <div class="footer-container">

      <!-- Bloc gauche : logo + slogan -->
      <div class="footer-left">
        <img height="151" width="372" src="https://msd-media.com/assets/img/logo-black.webp" alt="Logo MSD Media" class="footer-logo" loading="lazy" decoding="async">
        <p class="footer-contact-text"><span class="footer-contact-title" data-i18n="footer_contact_title">Nous contacter</span><br><a href="mailto:maxens.soldan@msd-media.com" class="js-email-link" data-u="maxens.soldan" data-d="msd-media.com">maxens.soldan@msd-media.com</a></p>
      </div>

      <div class="footer-offices">
        <article class="footer-office-card">
          <p class="footer-office-city">Annecy</p><p class="footer-office-time" data-office-tz="Europe/Paris" aria-label="Heure locale à Annecy"></p>          <p class="footer-office-address">6 Rue Paul Guiton <br> 74000 Annecy, France</p>
        </article>
        <article class="footer-office-card">
          <p class="footer-office-city">Munich</p><p class="footer-office-time" data-office-tz="Europe/Berlin" aria-label="Heure locale à Munich"></p>          <p class="footer-office-address">Munich, Bavière, Allemagne</p>
        </article>
      </div>

      <!-- Bloc droit : contact + réseaux -->
      <div class="footer-contact">
        <div class="footer-social">
          <a href="https://www.linkedin.com/in/maxens-soldan/" target="_blank" aria-label="Profil LinkedIn" rel="noopener noreferrer"><i
              class="fa-brands fa-linkedin"></i></a>
          <a href="https://www.instagram.com/msdmedia.agency/" target="_blank" aria-label="Profil Instagram" rel="noopener noreferrer"><i
              class="fa-brands fa-instagram"></i></a>
          <a href="https://www.facebook.com/profile.php?id=61583486653079" target="_blank" aria-label="Page Facebook" rel="noopener noreferrer"><i
              class="fa-brands fa-facebook"></i></a>
          <a href="https://wa.me/33783141287" target="_blank" aria-label="Contacter sur WhatsApp" rel="noopener noreferrer"><i
              class="fa-brands fa-whatsapp"></i></a>
          <a href="mailto:maxens.soldan@msd-media.com" class="js-email-link" data-u="maxens.soldan" data-d="msd-media.com" aria-label="E-mail"><i class="fa-solid fa-envelope"></i></a>
        </div>
      </div>
    </div>

    <div class="footer-award">
      <a class="footer-award-tag" href="https://www.sorank.com/fr/blog-geo-seo/meilleures-agences-creation-de-sites-france" target="_blank" rel="nofollow noopener noreferrer"><svg class="flag-fr" viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#002654"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ce1126"/></svg>Top 7 des agences web en France</a>
    </div>
    <!-- Villes SEO -->
    <div class="footer-cities">
      <ul>
        <li><a href="https://msd-media.com/agence-web-annecy/">Annecy</a></li>
        <li><a href="https://msd-media.com/agence-web-chambery/">Chambéry</a></li>
        <li><a href="https://msd-media.com/agence-web-geneve/">Genève</a></li>
        <li><a href="https://msd-media.com/agence-web-strasbourg/">Strasbourg</a></li>
        <li><a href="https://msd-media.com/agence-web-munich/">Munich</a></li>
      </ul>
    </div>

    <div class="footer-columns">
      <div class="footer-column">
        <p class="footer-column__title" data-i18n="footer_col_company">Entreprise</p>
        <ul>
          <li><a href="https://msd-media.com/a-propos/" data-i18n="footer_about">À propos</a></li>
          <li><a href="https://msd-media.com/realisations/" data-i18n="footer_references">Références</a></li>
          <li><a href="https://msd-media.com/tarifs/" data-i18n="nav_pricing">Tarifs</a></li>
          <li><a href="https://msd-media.com/creation-landing-page/" data-i18n="footer_landing_page">Création de landing page</a></li>
          <li><a href="https://msd-media.com/creation-site-web-annecy/" data-i18n="footer_site_annecy">Création de site web Annecy</a></li>
          <li><a href="https://msd-media.com/contact/" data-i18n="footer_contact_commercial">Contact commercial</a></li>
          <li><a href="https://msd-media.com/reserver-un-appel/" data-i18n="footer_book_call">Réserver un appel</a></li>
        </ul>
      </div>
      <div class="footer-column">
        <p class="footer-column__title" data-i18n="footer_col_resources">Ressources</p>
        <ul>
          <li><a href="https://msd-media.com/blog/" data-i18n="nav_blog">Blog</a></li>
          <li><a href="https://msd-media.com/glossaire/" data-i18n="footer_glossary">Glossaire</a></li>
          <li><a href="https://msd-media.com/outils/" data-i18n="footer_tools">Outils gratuits</a></li>
          <li><a href="https://msd-media.com/recrutement/" data-i18n="nav_recruitment">Recrutement</a></li>
          <li><a href="https://msd-media.com/presse/" data-i18n="nav_press">Presse</a></li>
          <li><a href="https://msd-media.com/affiliation/" data-i18n="nav_affiliation">Affiliation</a></li>
        </ul>
      </div>
    </div>


    <!-- Mentions légales -->
    <div class="footer-legal">
      <a href="https://msd-media.com/terms/mentions.html" target="_blank" data-i18n="footer_legal_mentions" rel="noopener noreferrer">Mentions légales</a>
      <a href="https://msd-media.com/terms/politique-confidentialite.html" target="_blank" data-i18n="footer_privacy_policy" rel="noopener noreferrer">Politique de confidentialité</a>
      <a href="https://msd-media.com/terms/cgv.html" target="_blank" data-i18n="footer_terms_sale" rel="noopener noreferrer">Conditions générales de vente</a>
      <a href="https://msd-media.com/plan-du-site/" data-i18n="footer_sitemap">Plan du site</a>
      <a href="https://msd-media.com/en/" hreflang="en" lang="en">English version</a>
    </div>
    <!-- Partenaires & appartenances -->
    <div class="footer-partners">
      <a class="footer-partner" href="https://lafrenchtechalpes.fr/annuaire/01a15924-cfef-7b8f-934e-6788da8a897b"
         target="_blank" rel="noopener noreferrer">
        <img class="footer-partner__logo footer-partner__logo--invert"
             src="https://msd-media.com/assets/img/logos/french-tech-full.webp"
             alt="La French Tech" width="146" height="220" loading="lazy" decoding="async">
        <span>Membre French Tech Alpes</span>
      </a>
      <a class="footer-partner" href="https://www.designrush.com/agency/profile/msd-media"
         target="_blank" rel="nofollow sponsored noopener noreferrer">
        <img class="footer-partner__logo"
             src="https://msd-media.com/assets/img/logos/designrush-mark.webp"
             alt="DesignRush" width="123" height="220" loading="lazy" decoding="async">
        <span>Verified by Designrush</span>
      </a>
      <div class="footer-partner-lfdn">
        <a class="footer-partner" href="https://www.lafabriquedunet.fr/agences/agence/msd-media"
           target="_blank" rel="noopener noreferrer">
          <img class="footer-partner__logo footer-partner__logo--invert footer-partner__logo--lfdn"
               src="https://msd-media.com/assets/img/logos/la-fabrique-du-net.svg"
               alt="La Fabrique du Net" width="771" height="105" loading="lazy" decoding="async">
          <span>Agence certifiée La Fabrique du Net</span>
        </a>
        <script src="https://www.lafabriquedunet.fr/agences/badge/msd-media/badge.js?color=black" defer></script>
      </div>
      <a class="footer-partner" href="https://www.sortlist.com/fr/agency/msd-media"
         target="_blank" rel="nofollow noopener noreferrer">
        <img class="footer-partner__logo footer-partner__logo--invert footer-partner__logo--sortlist"
             src="https://msd-media.com/assets/img/logos/sortlist-verified.webp"
             alt="Sortlist" width="512" height="144" loading="lazy" decoding="async">
        <span>Agence vérifiée Sortlist</span>
      </a>
    </div>
    <!-- Copyright -->
    <div class="footer-bottom">
      <p>&copy; <span class="copyright-year">2026</span> <span data-i18n="footer_copyright">MSD Media. Tous droits réservés.</span></p>
    </div>
</footer>`;
}

// Offre MSD Media liée à l'article : [lien, titre, texte, étiquette]. Repli générique pour les articles sans offre dédiée.
function serviceForPost(post) {
  const health = {
    'site-internet-dentiste-ce-qui-est-autorise': ['/site-web-dentiste/', 'Un site pour votre cabinet dentaire', 'Présentez votre cabinet, vos soins et vos honoraires avec une structure claire. Nous cadrons les contenus avec vous avant la conception.'],
    'site-internet-medecine-esthetique-ce-qui-est-autorise': ['/site-web-medecine-esthetique/', 'Votre site de médecine esthétique', 'Découvrez notre approche pour les médecins esthétiques et les réalisations Merz Aesthetics : parcours, contenus et prise de rendez-vous.'],
    'mentions-legales-site-psychologue': ['/site-web-psychologue/', 'Un site de psychologue clair et conforme', 'Présentez votre approche, vos séances et vos conditions d’exercice, avec votre titre et votre numéro RPPS bien visibles. Première version en 7 jours, version finale en 21 jours à compter de la réception de vos éléments.'],
    'avis-google-medecin-que-repondre': ['/site-web-medecin/', 'Un site qui présente votre cabinet avec justesse', 'Informations pratiques, présentation des soins et accès à la prise de rendez-vous : découvrez notre approche pour les professionnels de santé.']
  };
  if (health[post.slug]) return [...health[post.slug], 'Santé'];
  const context = [post.slug, post.title, post.keyword, ...(post.tags || [])].join(' ');
  if (/landing.page|conversion|\bcro\b/i.test(context)) {
    return ['/creation-landing-page/', 'Une landing page pour votre prochaine campagne', 'Copywriting, design sur mesure, développement mobile et SEO on-page. Première version en 7 jours, version finale en 21 jours à compter de la réception de vos éléments.', 'Landing page'];
  }
  return null;
}

// Barre latérale (sous le sommaire, collante sur ordinateur).
function renderSideCta(post) {
  const service = serviceForPost(post);
  const href = service ? service[0] : '/tarifs/';
  const title = service ? service[1] : 'Un site qui transforme vos visiteurs en clients';
  return `<div class="blog-side-cta"><p class="blog-side-cta__label">MSD Media</p><p class="blog-side-cta__title">${escapeHtml(title)}</p><a class="btn btn--primary btn--block blog-side-cta__btn" href="/reserver-un-appel/">Réserver un appel</a><a class="blog-side-cta__link" href="${href}">${service ? 'Découvrir l’offre' : 'Voir les offres'} <span aria-hidden="true">→</span></a></div>`;
}

// Appel au milieu de l'article : inséré avant le titre de section du milieu (articles d'au moins 4 sections).
function insertInlineCta(articleHtml) {
  const heads = [...articleHtml.matchAll(/<h2\b[^>]*id="([^"]*)"[^>]*>/g)]
    .filter((m) => !/^(reponse-courte|questions-frequentes|faq|sources)$/.test(m[1]));
  if (heads.length < 4) return articleHtml;
  const target = heads[Math.floor(heads.length / 2)];
  const cta = `<aside class="blog-inline-cta" aria-label="Réserver un appel"><div class="blog-inline-cta__text"><p class="blog-inline-cta__title">Une question sur votre site ?</p><p>Réservez un appel de 30 minutes en visio avec Maxens : nous regardons votre situation ensemble, sans engagement.</p></div><a class="btn btn--primary blog-inline-cta__btn" href="/reserver-un-appel/">Réserver un appel <span aria-hidden="true">→</span></a></aside>\n`;
  return articleHtml.slice(0, target.index) + cta + articleHtml.slice(target.index);
}


function renderServiceCta(post) {
  // Tous les articles ont un encadré de fin : l'offre liée au sujet, sinon l'offre générale.
  const service = serviceForPost(post) || ['/tarifs/', 'Un site qui transforme vos visiteurs en clients', 'Sites et landing pages sur mesure : copywriting, design, développement et SEO on-page. Première version en 7 jours, version finale en 21 jours à compter de la réception de vos éléments.', 'Sites sur mesure'];
  const label = service[3];
  return `<aside class="blog-service-cta" aria-label="Accompagnement MSD Media"><div class="blog-service-cta__body"><p class="blog-service-cta__tag">MSD Media · ${label}</p><h2>${escapeHtml(service[1])}</h2><p>${escapeHtml(service[2])}</p></div><div class="blog-service-cta__actions"><a class="btn btn--primary blog-service-cta__primary" href="${service[0]}">${service[0] === '/tarifs/' ? 'Voir les offres' : 'Découvrir l’offre'} <span aria-hidden="true">→</span></a><a class="blog-service-cta__secondary" href="/reserver-un-appel/">ou réserver un appel de 30 min</a></div></aside>`;
}

function renderArticlePage(post, allPosts) {
  const pageUrl = `${SITE_URL}/blog/articles/${post.slug}/`;
  const imageRaw = resolvePostImage(post);
  const image = imagePathForPage(imageRaw, '../../../assets');
  const imageAbsolute = toAbsoluteUrl(imageRaw);
  const keywords = [post.keyword, ...(post.tags || [])].filter(Boolean).join(', ');

  const breadcrumbJsonLd = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Accueil', item: { '@id': SITE_URL + '/' } },
      { '@type': 'ListItem', position: 2, name: 'Blog', item: { '@id': SITE_URL + '/blog/' } },
      { '@type': 'ListItem', position: 3, name: post.title, item: { '@id': pageUrl } }
    ]
  };

  const articleJsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: post.title,
    description: post.description,
    image: imageAbsolute,
    author: {
      '@type': 'Person',
      '@id': `${SITE_URL}/#maxens-soldan`,
      name: AUTHOR,
      url: `${SITE_URL}/blog/articles/maxens-soldan/`,
      jobTitle: 'Fondateur & CEO',
      worksFor: { '@id': `${SITE_URL}/#organization` },
      sameAs: AUTHOR_SAME_AS
    },
    publisher: {
      '@type': 'Organization',
      name: BRAND,
      logo: {
        '@type': 'ImageObject',
        url: `${SITE_URL}/assets/img/logo-black.webp`
      }
    },
    datePublished: post.date,
    dateModified: post.updated || post.date,
    mainEntityOfPage: {
      '@type': 'WebPage',
      '@id': pageUrl
    },
    articleSection: 'Blog SEO',
    inLanguage: 'fr-FR',
    keywords: (post.tags || []).join(', ')
  };
  const faqJsonLd = buildArticleFaqJsonLd(post, pageUrl);

  const related = getRelated(allPosts, post);
  const minutesLabel = post.reading.minutes === 1 ? '1 minute' : `${post.reading.minutes} minutes`;
  const relatedHtml = renderRelatedCards(related);

  return `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="content-language" content="fr-FR" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>${escapeHtml(post.seoTitle || `${post.title} | ${BRAND}`)}</title>
  <meta name="description" content="${escapeHtml(post.description)}" />
  <meta name="keywords" content="${escapeHtml(keywords)}" />
  <meta name="robots" content="${post.noindex ? 'noindex, follow' : 'index, follow, max-snippet:-1, max-image-preview:large'}" />
  <link rel="canonical" href="${pageUrl}" />

  <meta property="og:type" content="article" />
  <meta property="og:title" content="${escapeHtml(post.seoTitle || post.title)}" />
  <meta property="og:description" content="${escapeHtml(post.description)}" />
  <meta property="og:url" content="${pageUrl}" />
  <meta property="og:image" content="${escapeHtml(imageAbsolute)}" />
  <meta property="og:site_name" content="${BRAND}" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${escapeHtml(post.seoTitle || post.title)}" />
  <meta name="twitter:description" content="${escapeHtml(post.description)}" />
  <meta name="twitter:image" content="${escapeHtml(imageAbsolute)}" />

  <link rel="icon" type="image/png" href="${SITE_URL}/assets/img/favicon-96x96.png" sizes="96x96" />
  <link rel="icon" type="image/svg+xml" href="${SITE_URL}/assets/img/favicon.svg" />
  <link rel="shortcut icon" href="${SITE_URL}/assets/img/favicon.ico" />

<link rel="stylesheet" href="../../../assets/css/style.css" />
  <link rel="stylesheet" href="../../../assets/css/responsive.css" />
  <link rel="stylesheet" href="../../../assets/css/fontawesome-subset.css">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=Inter+Tight:wght@400..700&family=Manrope:wght@400..700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../assets/css/light-v1.css">
  <link rel="stylesheet" href="../../../assets/css/theme-v2.css">
  <link rel="stylesheet" href="../../../assets/css/pages-v2.css">

  <script type="application/ld+json">${JSON.stringify(articleJsonLd)}</script>
  <script type="application/ld+json">${JSON.stringify(breadcrumbJsonLd)}</script>
  ${faqJsonLd ? `<script type="application/ld+json">${JSON.stringify(faqJsonLd)}</script>` : ''}
</head>
<body class="blog-article-page" data-asset-base="../../../assets">
  ${renderSiteHeader()}

  <main>
    <section class="hero">
      <div class="blog-article-hero__row">
        <div class="blog-article-hero__text">
          <p class="blog-breadcrumb blog-breadcrumb--hero"><a href="/blog/">Blog</a> <span aria-hidden="true">/</span> <span class="blog-breadcrumb__current">${escapeHtml(post.title)}</span></p>
          <p class="section-tag section-tag--dark">${escapeHtml(post.category || 'IA')}</p>
          <h1 class="hero__title"><span>${escapeHtml(post.title)}</span></h1>
          <p class="blog-article-meta">${AUTHOR_BYLINE}<i class="fa-regular fa-clock" aria-hidden="true"></i> ${minutesLabel} <span class="blog-article-meta__dot" aria-hidden="true">&middot;</span> Publié le <time datetime="${escapeHtml(post.date)}">${escapeHtml(formatFrenchDate(post.date))}</time>${post.updated > post.date ? ` · Mis à jour le <time datetime="${escapeHtml(post.updated)}">${escapeHtml(formatFrenchDate(post.updated))}</time>` : ''}</p>
        </div>
        <div class="blog-article-cover">
          ${renderCoverImg(image)}
        </div>
      </div>
    </section>

    <section class="section-grid blog-article-shell">
      <aside class="blog-side"><div class="blog-toc" id="blog-toc"></div>${renderSideCta(post)}</aside>
      <article class="blog-article-content" itemscope itemtype="https://schema.org/Article">
        <meta itemprop="headline" content="${escapeHtml(post.title)}" />
        <meta itemprop="datePublished" content="${escapeHtml(post.date)}" />
        <meta itemprop="dateModified" content="${escapeHtml(post.updated || post.date)}" />
        <meta itemprop="author" content="${AUTHOR}" />

        ${renderAiSummaryHtml(pageUrl)}
        ${post.slug === 'maxens-soldan' ? `<img src="${escapeHtml(image)}" alt="${escapeHtml(post.title)}" loading="lazy" style="width:100%;border-radius:18px;margin-bottom:1.25rem;" />` : ''}
        ${insertInlineCta(post.html)}
        ${renderServiceCta(post)}
        ${renderPreferredSourceHtml()}
      </article>
    </section>
    ${relatedHtml}
  </main>

  ${renderBookingSection('../../../assets')}
  ${renderFullFooter('../../../assets')}

  <script src="../../../assets/js/theme-v2.js" defer></script>
  <script src="../../../assets/js/script.js" defer></script>
</body>
</html>`;
}

function renderBlogIndex(posts) {
  const cards = posts
    .map((post) => {
      const topicTag = getCardTopicTag(post);
      const image = imagePathForPage(getListingImage(post), '../assets');
      // Date visible sur la liste : la fraîcheur compte pour les lecteurs, Google et les IA.
      const cardDate = post.updated > post.date ? post.updated : post.date;
      return `<a href="/blog/articles/${post.slug}/" class="blog-card" data-title="${escapeHtml(post.title.toLowerCase())}" data-desc="${escapeHtml((post.description || '').toLowerCase())}">
        <img src="${escapeHtml(image)}" alt="" loading="lazy" decoding="async">
        <span class="blog-card__content">
          <h3 class="blog-card__title">${escapeHtml(post.title)}</h3>
          <span class="blog-card__details">
            <span class="blog-card__duration"><i class="fa-regular fa-clock" aria-hidden="true"></i> ${post.reading?.minutes || 1} min</span>
            ${cardDate ? `<time class="blog-card__date" datetime="${escapeHtml(cardDate)}">${escapeHtml(formatFrenchDate(cardDate))}</time>` : ''}
            <span class="blog-card__tag">${escapeHtml(topicTag.label)}</span>
          </span>
        </span>
      </a>`;
    })
    .join('\n');

  // Données structurées de la liste : le blog, ses articles récents et le fil d'Ariane.
  const blogJsonLd = {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'Blog',
        '@id': `${SITE_URL}/blog/#blog`,
        url: `${SITE_URL}/blog/`,
        name: 'Blog MSD Media',
        description: 'Articles MSD Media sur le SEO, la création de site web, les landing pages et la conversion.',
        inLanguage: 'fr-FR',
        publisher: { '@id': `${SITE_URL}/#organization` },
        blogPost: posts.slice(0, 20).map((post) => ({
          '@type': 'BlogPosting',
          headline: post.title,
          url: `${SITE_URL}/blog/articles/${post.slug}/`,
          ...(post.date ? { datePublished: post.date } : {})
        }))
      },
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          { '@type': 'ListItem', position: 1, name: 'Accueil', item: `${SITE_URL}/` },
          { '@type': 'ListItem', position: 2, name: 'Blog', item: `${SITE_URL}/blog/` }
        ]
      }
    ]
  };

  return `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="content-language" content="fr-FR" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Blog MSD Media | SEO, Sites Web, Landing Pages & Conversion</title>
  <meta name="description" content="Articles MSD Media sur le SEO, la création de site web, les landing pages et la conversion. Guides concrets pour développer votre visibilité et vos résultats." />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="${SITE_URL}/blog/" />
  <meta property="og:title" content="Blog MSD Media | SEO, Sites Web, Landing Pages & Conversion" />
  <meta property="og:description" content="Articles MSD Media sur le SEO, la création de site web, les landing pages et la conversion." />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="${SITE_URL}/blog/" />
  <meta property="og:image" content="${toAbsoluteUrl(DEFAULT_LISTING_IMAGE)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Blog MSD Media | SEO, Sites Web, Landing Pages & Conversion" />
  <meta name="twitter:description" content="Articles MSD Media sur le SEO, la création de site web, les landing pages et la conversion." />
  <meta name="twitter:image" content="${toAbsoluteUrl(DEFAULT_LISTING_IMAGE)}" />
  <script type="application/ld+json">${JSON.stringify(blogJsonLd)}</script>
  <link rel="icon" type="image/png" href="${SITE_URL}/assets/img/favicon-96x96.png" sizes="96x96" />
  <link rel="icon" type="image/svg+xml" href="${SITE_URL}/assets/img/favicon.svg" />
  <link rel="shortcut icon" href="${SITE_URL}/assets/img/favicon.ico" />
<link rel="stylesheet" href="../assets/css/style.css" />
  <link rel="stylesheet" href="../assets/css/responsive.css" />
  <link rel="stylesheet" href="../assets/css/fontawesome-subset.css">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=Inter+Tight:wght@400..700&family=Manrope:wght@400..700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../assets/css/light-v1.css">
  <link rel="stylesheet" href="../assets/css/theme-v2.css">
  <link rel="stylesheet" href="../assets/css/pages-v2.css">
  <link rel="stylesheet" href="../assets/css/blog-directory.css">
</head>
<body class="blog-index-page" data-asset-base="../assets">
  ${renderSiteHeader()}

  <main>
    <section class="hero">
      <p class="section-tag section-tag--dark">Blog MSD Media</p>
      <h1 class="hero__title"><span>Conseils, analyses et stratégies</span></h1>
      <p class="hero__subheading">Des guides concrets pour mieux comprendre le web, améliorer votre visibilité et transformer votre site en levier de croissance.</p>
      <div class="hero__actions" aria-label="Actions principales">
        <a class="hero__btn hero__btn--primary" href="https://msd-media.com/reserver-un-appel/">Réserver un appel</a>
        <a class="hero__btn hero__btn--secondary" href="/agence-web-annecy/">Découvrir l'agence</a>
      </div>
      ${renderPreferredSourceHtml('hero')}
    </section>

    ${renderBlogFeaturedCarousel(posts)}

    <section class="blog-search" aria-label="Recherche d'articles">
      <div class="blog-search__inner">
        <h2 class="blog-grid-heading">Nos derniers articles</h2>
        <span class="blog-search__icon" aria-hidden="true"><i class="fa-solid fa-magnifying-glass"></i></span>
        <input id="blog-search-input" class="blog-search__input" type="search" placeholder="Rechercher un article..." autocomplete="off" />
        <p id="blog-search-empty" class="blog-search__empty" hidden>Aucun article trouvé.</p>
      </div>
    </section>

    <section class="case-studies-section">
      <div class="case-studies-inner">
        <div class="blog-grid">
          ${cards}
        </div>
      </div>
    </section>
  </main>

  ${renderHomeAiProof()}

  ${renderCalSection()}
  ${renderFullFooter('../assets')}

  <script src="../assets/js/theme-v2.js" defer></script>
  <script src="../assets/js/script.js"></script>
  <script>
    (() => {
      const root = document.querySelector('[data-blog-carousel]');
      if (!root) return;
      if (root.dataset.carouselReady === 'true') return;
      const track = root.querySelector('[data-blog-carousel-track]');
      const slides = Array.from(root.querySelectorAll('.blog-hero-carousel__slide'));
      const dots = Array.from(root.querySelectorAll('[data-blog-carousel-dot]'));
      const prev = root.querySelector('[data-blog-carousel-prev]');
      const next = root.querySelector('[data-blog-carousel-next]');
      if (!track || !slides.length) return;

      let current = 0;
      const goTo = (index) => {
        current = (index + slides.length) % slides.length;
        track.style.transform = 'translateX(-' + current * 100 + '%)';
        dots.forEach((dot, dotIndex) => dot.classList.toggle('is-active', dotIndex === current));
      };

      prev?.addEventListener('click', () => goTo(current - 1));
      next?.addEventListener('click', () => goTo(current + 1));
      dots.forEach((dot, index) => dot.addEventListener('click', () => goTo(index)));
    })();

    (() => {
      const input = document.getElementById('blog-search-input');
      const empty = document.getElementById('blog-search-empty');
      const cards = Array.from(document.querySelectorAll('.blog-card'));
      if (!input || !cards.length) return;

      const applyFilter = () => {
        const query = input.value.trim().toLowerCase();
        let visible = 0;
        cards.forEach((card) => {
          const title = card.querySelector('.blog-card__title')?.textContent || '';
          const tag = card.querySelector('.blog-card__tag')?.textContent || '';
          const description = card.dataset.desc || '';
          const haystack = (title + ' ' + tag + ' ' + description).toLowerCase();
          const matches = !query || haystack.includes(query);
          card.style.display = matches ? '' : 'none';
          if (matches) visible += 1;
        });
        if (empty) empty.hidden = visible !== 0;
      };

      input.addEventListener('input', applyFilter);
    })();
  </script>
</body>
</html>`;
}

function removeClassedDivBlock(html, className) {
  const classNeedle = `class="${className}"`;
  let output = html;
  let start = output.indexOf(classNeedle);

  while (start !== -1) {
    start = output.lastIndexOf('<div', start);
    if (start === -1) break;

    const tagRe = /<\/?div\b[^>]*>/gi;
    tagRe.lastIndex = start;
    let depth = 0;
    let end = -1;
    let match;

    while ((match = tagRe.exec(output))) {
      if (match[0].startsWith('</')) {
        depth -= 1;
        if (depth === 0) {
          end = tagRe.lastIndex;
          break;
        }
      } else {
        depth += 1;
      }
    }

    if (end === -1) break;
    output = `${output.slice(0, start)}\n        ${output.slice(end)}`;
    start = output.indexOf(classNeedle, start);
  }

  return output;
}

function enforceTextOnlyPolicyOnAllArticlePages(allPosts = []) {
  if (!fs.existsSync(OUTPUT_DIR)) return;
  const postsBySlug = new Map(allPosts.map((post) => [post.slug, post]));
  const dirs = fs
    .readdirSync(OUTPUT_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name);

  dirs.forEach((slug) => {
    const filePath = path.join(OUTPUT_DIR, slug, 'index.html');
    if (!fs.existsSync(filePath)) return;
    let html = fs.readFileSync(filePath, 'utf8');
    if (html.includes('<!-- msd-v2 -->')) return; // article au modèle V2, converti par lab/v2-blog.py
    html = html.replace(/(?:<div class="top-announcement"[\s\S]*?<\/div>\s*(?:<!--[^>]*-->\s*)?)*<header class="(?:navbar|nav)"[\s\S]*?<\/header>/i, renderSiteHeader());

    // Pages retouchées à la main : on ne met à jour que l'en-tête, sans
    // reconstruire le hero ni le corps, pour ne pas écraser la mise en page.
    if (HAND_TUNED_ARTICLE_SLUGS.has(slug)) {
      const published = html.match(/"datePublished"\s*:\s*"([^"]+)"/)?.[1];
      const modified = html.match(/"dateModified"\s*:\s*"([^"]+)"/)?.[1];
      if (published && modified && modified > published && !html.includes(`datetime="${modified}"`)) {
        html = html.replace(/(<p class="blog-article-meta">[\s\S]*?)(<\/p>)/i,
          `$1 · Mis à jour le <time datetime="${escapeHtml(modified)}">${escapeHtml(formatFrenchDate(modified))}</time>$2`);
      }
      if (!html.includes('blog-article-meta__author')) {
        html = html.replace('<p class="blog-article-meta">', `<p class="blog-article-meta">${AUTHOR_BYLINE}`);
      }
      fs.writeFileSync(filePath, addImageDimensions(injectTracking(html), path.dirname(filePath)), 'utf8');
      return;
    }

    const dateRaw =
      (html.match(/"datePublished"\s*:\s*"([^"]+)"/i) || [])[1] ||
      (html.match(/<meta itemprop="datePublished" content="([^"]+)"/i) || [])[1] ||
      new Date().toISOString().slice(0, 10);

    const articleBlock = (html.match(/<article\b[\s\S]*?<\/article>/i) || [])[0] || '';
    const pageUrl =
      (html.match(/<link rel="canonical" href="([^"]+)"/i) || [])[1] ||
      `${SITE_URL}/blog/articles/${slug}/`;
    const pageTitle =
      (html.match(/<title>([^<]+)<\/title>/i) || [])[1] ||
      slug.replace(/-/g, ' ');
    const readTime = estimateReadTimeFromHtml(articleBlock);
    const minutesLabel = readTime.minutes === 1 ? '1 minute' : `${readTime.minutes} minutes`;

    // Rebuild the hero (breadcrumb, tag, title, meta, author, cover image —
    // no CTA buttons) whether or not it's already in the new shape, keeping
    // this pass idempotent and self-healing for hand-authored/legacy pages.
    const heroRe = /<section class="hero">[\s\S]*?<\/section>\s*(?:<div class="blog-article-cover">[\s\S]*?<\/div>\s*)?/i;
    const heroMatch = html.match(heroRe);
    if (heroMatch) {
      const oldBlock = heroMatch[0];
      const titleSpan =
        (oldBlock.match(/<h1 class="hero__title"><span>([\s\S]*?)<\/span><\/h1>/i) || [])[1] || escapeHtml(pageTitle);
      const existingTag =
        (oldBlock.match(/<(?:h2|p) class="section-tag section-tag--dark">([\s\S]*?)<\/(?:h2|p)>/i) || [])[1];
      const tagLabel = existingTag && existingTag.trim() ? existingTag.trim() : 'IA';
      // Chaque article garde sa propre image (frontmatter), plus de cover unique forcée.
      const postForImage = postsBySlug.get(slug);
      // Article sans source (ancien HTML) : la date de modification vient de son JSON-LD.
      const updatedDate = postForImage?.updated || (html.match(/"dateModified"\s*:\s*"([^"]+)"/) || [])[1] || dateRaw;
      const coverSrc = postForImage
        ? imagePathForPage(resolvePostImage(postForImage), '../../../assets')
        : '../../../assets/img/img-cover.webp';
      const newBlock = `<section class="hero">
      <div class="blog-article-hero__row">
        <div class="blog-article-hero__text">
          <p class="blog-breadcrumb blog-breadcrumb--hero"><a href="/blog/">Blog</a> <span aria-hidden="true">/</span> <span class="blog-breadcrumb__current">${titleSpan}</span></p>
          <p class="section-tag section-tag--dark">${escapeHtml(tagLabel)}</p>
          <h1 class="hero__title"><span>${titleSpan}</span></h1>
          <p class="blog-article-meta">${AUTHOR_BYLINE}<i class="fa-regular fa-clock" aria-hidden="true"></i> ${minutesLabel} <span class="blog-article-meta__dot" aria-hidden="true">&middot;</span> Publié le <time datetime="${escapeHtml(dateRaw)}">${escapeHtml(formatFrenchDate(dateRaw))}</time>${updatedDate > dateRaw ? ` · Mis à jour le <time datetime="${escapeHtml(updatedDate)}">${escapeHtml(formatFrenchDate(updatedDate))}</time>` : ''}</p>
        </div>
        <div class="blog-article-cover">
          ${renderCoverImg(coverSrc)}
        </div>
      </div>
    </section>

`;
      html = html.replace(oldBlock, newBlock);
    }

    // Drop the duplicated author block that used to live in the white
    // content area now that it lives in the hero.
    html = html.replace(
      /\s*<div class="blog-article-author">[\s\S]*?<\/div>\s*(?=<div class="blog-article-share">)/i,
      '\n\n        '
    );

    // Drop share widgets and rebuild the AI summary from the canonical
    // constant below. The summary has nested divs, so remove it structurally.
    html = html.replace(/\s*<div class="blog-article-share(?: blog-article-share--bottom)?">[\s\S]*?<\/div>\s*/gi, '\n        ');
    html = removeClassedDivBlock(html, 'blog-ai-summary');

    html = html.replace(/(<section class="section-grid blog-article-shell">[\s\S]*?<\/section>)/i, (sectionHtml) => {
      let cleaned = sectionHtml.replace(/<article\b[^>]*>[\s\S]*?<\/article>/i, (articleHtml) =>
        // Les images éditoriales (<figure class="blog-figure">) sont conservées.
        articleHtml.replace(/(<figure class="blog-figure">)?<img\b[^>]*>\s*/gi, (m, figure) => (figure ? m : ''))
      );
      if (slug === 'maxens-soldan') {
        cleaned = cleaned.replace(
          /(<article[^>]*>[\s\S]*?<meta itemprop="author"[^>]*>\s*)/i,
          `$1\n        <img src="../../../assets/img/blog/maxens-soldan.webp" alt="Qui est Maxens Soldan ? Fondateur &amp; CEO de MSD Media" loading="lazy" style="width:100%;border-radius:18px;margin-bottom:1.25rem;" />\n`
        );
      }
      return cleaned;
    });

    // Re-add the AI-summary badge inside the article. Its icons must survive
    // the text-only image policy above, so it's injected after that pass runs.
    if (/<meta itemprop="author"[^>]*>\s*/i.test(html)) {
      html = html.replace(
        /(<meta itemprop="author"[^>]*>)\s*/i,
        (m, meta) => `${meta}\n\n        ${renderAiSummaryHtml(pageUrl)}`
      );
    }

    const relatedSections = [...html.matchAll(/<section class="blog-related">[\s\S]*?<\/section>/gi)].map((m) => m[0]);
    const relatedLinks = [];
    relatedSections.forEach((section) => {
      const linkRegex = /<a[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi;
      let m;
      while ((m = linkRegex.exec(section))) {
        const href = m[1].trim();
        const inner = m[2];
        const cardTitle =
          (inner.match(/<h3[^>]*>([\s\S]*?)<\/h3>/i) || [])[1]?.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
        const text = cardTitle || inner
          .replace(/<[^>]+>/g, ' ')
          .replace(/\s+/g, ' ')
          .trim();
        const image =
          (inner.match(/<img[^>]*src="([^"]+)"/i) || [])[1] ||
          normalizePostImage('', slugFromBlogHref(href));
        if (href && text) {
          const relatedSlug = slugFromBlogHref(href);
          relatedLinks.push(postsBySlug.get(relatedSlug) || { slug: relatedSlug, href, text, title: text, image });
        }
      }
    });
    const currentPost = postsBySlug.get(slug) || {
      slug,
      title: pageTitle,
      date: dateRaw,
      tags: []
    };
    const relatedFallbacks = getRelated(allPosts, currentPost, 3);
    const uniqueRelatedLinks = [...relatedLinks, ...relatedFallbacks].filter((link, idx, arr) => {
      const linkSlug = link.slug || slugFromBlogHref(link.href || '');
      const linkKey = linkSlug || link.href;
      if (!linkKey || linkSlug === slug) return false;
      return arr.findIndex((x) => {
        const xSlug = x.slug || slugFromBlogHref(x.href || '');
        return (xSlug || x.href) === linkKey;
      }) === idx;
    });
    const relatedHtml = renderRelatedCards(uniqueRelatedLinks);

    html = html.replace(/<section class="blog-related">[\s\S]*?<\/section>/gi, '');
    html = html.replace(/<section class="blog-internal-links">[\s\S]*?<\/section>/gi, '');
    html = html.replace(/\s*<aside class="blog-preferred-source[\s\S]*?<\/aside>/gi, '');
    // Mise en page de lecture des anciens articles, comme les articles générés (idempotent) :
    // barre latérale (sommaire + appel), appel au milieu ; l'ancien encadré auteur est retiré.
    const legacyPost = { slug, title: pageTitle, keyword: '', tags: [] };
    html = html.replace(/<aside class="blog-side">[\s\S]*?<\/aside>/i, '<div class="blog-toc" id="blog-toc"></div>');
    html = html.replace('<div class="blog-toc" id="blog-toc"></div>', `<aside class="blog-side"><div class="blog-toc" id="blog-toc"></div>${renderSideCta(legacyPost)}</aside>`);
    html = html.replace(/<aside class="blog-inline-cta"[\s\S]*?<\/aside>\n?/gi, '');
    html = html.replace(/\s*<div class="blog-author-box">[\s\S]*?<\/div><\/div>/gi, '');
    html = html.replace(/(<article\b[^>]*>)([\s\S]*?)(<\/article>)/i, (m, open, inner, close) => {
      const body = insertInlineCta(inner).replace(/\s*<aside class="blog-service-cta"[\s\S]*?<\/aside>/gi, '');
      return `${open}${body.replace(/(\s*)(<aside class="blog-preferred-source|$)/, `\n        ${renderServiceCta(legacyPost)}$1$2`)}${close}`;
    });
    html = html.replace(/(\s*)(<\/article>\s*<\/section>)/i, `\n        ${renderPreferredSourceHtml()}$1$2`);
    html = html.replace(/(<\/article>\s*)<\/section>/i, `$1</section>${relatedHtml || ''}`);
    html = html.replace(/\s*<section class="ai-proof[\s\S]*?<\/section>\s*/gi, '\n');
    html = html.replace(/\s*<section class="booking-section"[\s\S]*?<\/section>\s*/gi, '\n');
    html = html.replace(/\s*<footer class="site-footer">[\s\S]*?<\/footer>\s*/gi, '\n');
    html = html.replace(/<\/main>/i, `</main>\n\n  ${renderBookingSection('../../../assets')}\n\n  ${renderFullFooter('../../../assets')}`);

    // Réparer aussi les anciennes FAQ, au lieu de conserver leur faux contenu.
    html = html.replace(/\s*<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi, (full, json) => {
      try { return JSON.parse(json)['@type'] === 'FAQPage' ? '' : full; } catch (_) { return full; }
    });
    const faqJsonLd = buildArticleFaqJsonLd({ title: pageTitle, html: articleBlock }, pageUrl);
    if (faqJsonLd) {
      html = html.replace(
        '</head>',
        `  <script type="application/ld+json">${JSON.stringify(faqJsonLd)}</script>\n</head>`
      );
    }

    // Les notes fabriquées (aggregateRating) sur des articles violent les
    // consignes structured data de Google : on les retire de tout JSON-LD.
    html = html.replace(
      /(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>\n?)/gi,
      (match, open, json, close) => {
        if (!/"aggregateRating"/.test(json)) return match;
        try {
          const obj = JSON.parse(json);
          if (obj['@type'] === 'Organization' && obj.aggregateRating && obj.mainEntityOfPage) {
            return '';
          }
          delete obj.aggregateRating;
          return `${open}${JSON.stringify(obj)}${close}`;
        } catch (_) {
          return match;
        }
      }
    );

    fs.writeFileSync(filePath, addImageDimensions(injectTracking(html), path.dirname(filePath)), 'utf8');
  });
}

function parseLegacyArticleIndex(slug = '') {
  const filePath = path.join(OUTPUT_DIR, slug, 'index.html');
  if (!fs.existsSync(filePath)) return null;
  const html = fs.readFileSync(filePath, 'utf8');

  const get = (regex) => {
    const match = html.match(regex);
    return match ? match[1].trim() : '';
  };

  const title =
    get(/<meta property="og:title" content="([^"]+)"/i) ||
    get(/<title>([^<]+)<\/title>/i) ||
    slug.replace(/-/g, ' ');
  const description =
    get(/<meta name="description" content="([^"]*)"/i) ||
    get(/<meta property="og:description" content="([^"]*)"/i);
  const image =
    get(/<meta property="og:image" content="([^"]+)"/i) ||
    get(/<img src="([^"]+)"/i) ||
    DEFAULT_IMAGE;
  const dateFromPage =
    get(/"datePublished"\s*:\s*"([^"]+)"/i) ||
    get(/<meta itemprop="datePublished" content="([^"]+)"/i) ||
    fs.statSync(filePath).mtime.toISOString().slice(0, 10);
  const date = LEGACY_DATE_OVERRIDES[slug] || dateFromPage;

  return {
    title,
    slug,
    date: date.slice(0, 10),
    description,
    tags: [],
    keyword: '',
    image: resolvePostImage({ image, slug }),
    status: 'published',
    reading: estimateReadTimeFromHtml((html.match(/<article\b[\s\S]*?<\/article>/i) || [''])[0] || '')
  };
}

function collectLegacyOnlyPosts(posts) {
  const knownSlugs = new Set(posts.map((p) => p.slug));
  const dirs = fs
    .readdirSync(OUTPUT_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name);

  const legacyPosts = [];
  dirs.forEach((slug) => {
    if (knownSlugs.has(slug)) return;
    const parsed = parseLegacyArticleIndex(slug);
    if (parsed) legacyPosts.push(parsed);
  });

  return legacyPosts;
}

function renderRss(posts) {
  const items = posts
    .slice(0, 50)
    .map((p) => {
      const link = `${SITE_URL}/blog/articles/${p.slug}/`;
      return `<item>
  <title><![CDATA[${p.title}]]></title>
  <link>${link}</link>
  <guid>${link}</guid>
  <pubDate>${new Date(p.date).toUTCString()}</pubDate>
  <description><![CDATA[${p.description}]]></description>
</item>`;
    })
    .join('\n');

  return `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
  <title>${BRAND} - Blog</title>
  <link>${SITE_URL}/blog/</link>
  <description>Articles SEO, création de site web et conversion</description>
  <language>fr-fr</language>
  ${items}
</channel>
</rss>`;
}

function renderBlogSitemap(posts) {
  const urls = posts
    .filter((p) => !p.noindex)
    .map((p) => `  <url>\n    <loc>${SITE_URL}/blog/articles/${p.slug}/</loc>\n    <lastmod>${p.updated || p.date}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.65</priority>\n  </url>`)
    .join('\n');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>`;
}

function patchMainSitemap() {
  const sitemapPath = path.join(ROOT, 'sitemap.xml');
  if (!fs.existsSync(sitemapPath)) return;

  let xml = fs.readFileSync(sitemapPath, 'utf8');
  const markerStart = '<!-- blog-articles:start -->';
  const markerEnd = '<!-- blog-articles:end -->';
  // Les articles sont déclarés uniquement dans blog/sitemap.xml (robots.txt
  // référence les deux fichiers). Nettoyer aussi les anciens blocs sans marqueur.
  xml = xml.replace(new RegExp(`${markerStart}[\\s\\S]*?${markerEnd}\\s*`), '');
  xml = xml.replace(/\s*<url>\s*<loc>https:\/\/msd-media\.com\/blog\/articles\/[\s\S]*?<\/url>/g, '');

  fs.writeFileSync(sitemapPath, xml, 'utf8');
}

function main() {
  ensureDir(OUTPUT_DIR);

  const files = readAllMarkdownFiles(SOURCE_DIR);
  if (!files.length) {
    console.error('Aucun fichier markdown trouvé dans blog/sources');
    process.exit(1);
  }

  const posts = [];

  files.forEach((filePath) => {
    const source = fs.readFileSync(filePath, 'utf8');
    const { data, body } = parseFrontmatter(source);
    const cleanedBody = stripLeadingMarkdownH1(body);
    const plain = markdownToPlainText(cleanedBody);
    const reading = estimateReadTime(plain);

    const title = data.title || path.basename(filePath, '.md');
    // Balise title distincte du H1 quand elle est fournie (sinon « titre | MSD Media »).
    const seoTitle = data.seoTitle ? String(data.seoTitle) : '';
    const slug = data.slug || slugify(title);
    const date = data.date || new Date().toISOString().slice(0, 10);
    const description = data.description || plain.slice(0, 155);
    const tags = Array.isArray(data.tags) ? data.tags : [];
    const keyword = data.keyword || tags[0] || '';
    const category = data.category || 'IA';
    const image = getLiveArticleImage(slug) || resolvePostImage({ image: data.image, slug });
    const noindex = data.noindex === true || data.noindex === 'true';
    // Date de mise à jour réelle (réécriture de fond) ; sinon la date de publication.
    const updated = /^\d{4}-\d{2}-\d{2}$/.test(String(data.updated || '')) ? String(data.updated) : date;
    const status = data.status || 'published';
    if (!['draft', 'review', 'published'].includes(status)) {
      throw new Error(`Statut invalide dans ${filePath}: ${status}`);
    }

    const { html, toc } = markdownToHtml(cleanedBody);

    posts.push({
      title,
      seoTitle,
      slug,
      date,
      description,
      tags,
      keyword,
      category,
      image,
      html,
      toc,
      reading,
      noindex,
      updated,
      status,
      sourceFile: path.basename(filePath)
    });
  });

  posts.sort((a, b) => new Date(b.date) - new Date(a.date));

  // Un article redirigé ne se publie plus : sa page serait masquée par le 301 et
  // chaque mention (index, RSS, sitemap) pointerait vers une redirection.
  const skipped = posts.filter((p) => REDIRECTED_ARTICLE_SLUGS.has(p.slug)).map((p) => p.slug);
  if (skipped.length) {
    console.log(`↪️  ${skipped.length} article(s) ignoré(s), URL redirigée dans vercel.json : ${skipped.join(', ')}`);
    for (let i = posts.length - 1; i >= 0; i -= 1) {
      if (REDIRECTED_ARTICLE_SLUGS.has(posts[i].slug)) posts.splice(i, 1);
    }
  }

  const legacyOnlyPosts = collectLegacyOnlyPosts(posts).filter((p) => !REDIRECTED_ARTICLE_SLUGS.has(p.slug));
  const allPostsForIndex = [...posts, ...legacyOnlyPosts].sort((a, b) => new Date(b.date) - new Date(a.date));

  posts.forEach((post) => {
    const dir = path.join(OUTPUT_DIR, post.slug);
    ensureDir(dir);
    const html = addImageDimensions(injectTracking(renderArticlePage(post, posts)), dir);
    fs.writeFileSync(path.join(dir, 'index.html'), html, 'utf8');
  });

  Object.entries(LEGACY_ALIASES).forEach(([legacySlug, targetSlug]) => {
    const targetDir = path.join(OUTPUT_DIR, targetSlug);
    const legacyDir = path.join(OUTPUT_DIR, legacySlug);
    const targetFile = path.join(targetDir, 'index.html');
    if (!fs.existsSync(targetFile)) return;
    ensureDir(legacyDir);
    fs.copyFileSync(targetFile, path.join(legacyDir, 'index.html'));
  });

  fs.writeFileSync(path.join(ROOT, 'blog', 'index.html'), addImageDimensions(injectTracking(renderBlogIndex(allPostsForIndex)), path.join(ROOT, 'blog')), 'utf8');
  fs.writeFileSync(path.join(ROOT, 'blog', 'feed.xml'), renderRss(posts), 'utf8');
  fs.writeFileSync(path.join(ROOT, 'blog', 'sitemap.xml'), renderBlogSitemap(allPostsForIndex), 'utf8');
  fs.writeFileSync(path.join(ROOT, 'blog', 'articles-manifest.json'), JSON.stringify(posts, null, 2), 'utf8');

  enforceTextOnlyPolicyOnAllArticlePages(allPostsForIndex);
  patchMainSitemap(allPostsForIndex);

  console.log(`✅ ${posts.length} articles générés dans blog/articles/`);
  console.log(`✅ ${legacyOnlyPosts.length} articles legacy ajoutés à blog/index.html`);
  console.log('✅ blog/index.html, blog/feed.xml, blog/sitemap.xml et sitemap.xml mis à jour');
}

main();
