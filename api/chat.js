// api/chat.js
// Assistant du site : reçoit la conversation, répond via l'API Groq (offre gratuite, compatible OpenAI)
// en s'appuyant uniquement sur la base de connaissances de api/_chat-knowledge.js.
// Variables Vercel : GROQ_API_KEY (obligatoire), GROQ_MODEL (facultatif).
// Journal des questions : seulement pour les visiteurs qui ont accepté les cookies (le widget envoie log: true).
// Chaque échange part vers le dashboard (CHAT_LOG_URL, ex. https://<dashboard>/api/chat-questions) avec
// CHAT_LOG_SECRET ; sans ces deux variables, rien n'est enregistré. Ni nom, ni e-mail, ni adresse IP.

import { SYSTEM_PROMPT, BOOKING_HINT, PRICE_HINT } from './_chat-knowledge.js';

// Modèles essayés dans l'ordre. Si Groq n'en reconnaît aucun (modèle retiré, accès restreint),
// on lit la liste des modèles disponibles pour cette clé et on prend le premier modèle de chat.
const PREFERRED = [process.env.GROQ_MODEL, 'openai/gpt-oss-120b', 'openai/gpt-oss-20b', 'qwen/qwen3.8-27b'].filter(Boolean);
const NOT_CHAT = /whisper|guard|tts|playai|orpheus|distil|prompt|embed|compound|allam/i;
let available = null;
// Question de prix explicite (« en combien de temps » n'en est pas une).
const PRICE_INTENT = /prix|tarif|co[uû]te?|co[uû]ts|budget|\bcher\b|devis|€|euros?|combien(?!\s+de\s+(temps|jours|semaines|mois|pages))|price|pricing|cost|how much|quote|\brates?\b/i;
const BOOKING_INTENT = /devis|projet|d[ée]marrer|commencer|lancer|rendez|rdv|appel|appeler|contact|joindre|parler|[ée]changer|disponib|travailler ensemble|quote|project|start|call|book|meeting|contact|reach/i;
const FALLBACK =
  "Je ne peux pas répondre pour le moment. Le plus simple : [réservez un appel de 30 minutes](https://msd-media.com/reserver-un-appel/) avec Maxens, ou écrivez à maxens.soldan@msd-media.com.";

// Limite simple par adresse IP (par instance serverless) : 20 messages par tranche de 10 minutes.
const hits = new Map();
function limited(ip) {
  const now = Date.now();
  const recent = (hits.get(ip) || []).filter((t) => now - t < 10 * 60 * 1000);
  recent.push(now);
  hits.set(ip, recent);
  return recent.length > 20;
}

async function ask(model, history, hint) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 9000);
  try {
    return await fetch('https://api.groq.com/openai/v1/chat/completions', {
      method: 'POST',
      signal: controller.signal,
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.GROQ_API_KEY}` },
      body: JSON.stringify({
        model,
        temperature: 0.5,
        // gpt-oss raisonne avant de répondre : on garde ce raisonnement court, il compte dans les tokens.
        ...(model.startsWith('openai/gpt-oss') ? { reasoning_effort: 'low' } : {}),
        max_completion_tokens: 900,
        messages: [{ role: 'system', content: `${SYSTEM_PROMPT}\n\n${hint}` }, ...history],
      }),
    });
  } finally {
    clearTimeout(timer);
  }
}

async function availableModels() {
  if (available) return available;
  const r = await fetch('https://api.groq.com/openai/v1/models', { headers: { Authorization: `Bearer ${process.env.GROQ_API_KEY}` } });
  if (!r.ok) {
    console.error(`[chat] liste des modèles : HTTP ${r.status} ${(await r.text()).slice(0, 300)}`);
    return [];
  }
  const ids = ((await r.json())?.data || []).filter((m) => m.active !== false).map((m) => m.id);
  console.error('[chat] modèles disponibles :', ids.join(', '));
  const chat = ids.filter((id) => !NOT_CHAT.test(id));
  available = [...PREFERRED.filter((id) => chat.includes(id)), ...chat.filter((id) => !PREFERRED.includes(id))];
  return available;
}

// Envoie la question et la réponse au dashboard. Attendu (1,5 s au plus) : une fonction serverless
// peut s'arrêter dès la réponse envoyée. Un échec ne bloque jamais la réponse au visiteur.
async function logExchange(body, history, reply) {
  if (body?.log !== true || !process.env.CHAT_LOG_URL || !process.env.CHAT_LOG_SECRET) return;
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 1500);
  try {
    await fetch(process.env.CHAT_LOG_URL, {
      method: 'POST',
      signal: controller.signal,
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.CHAT_LOG_SECRET}` },
      body: JSON.stringify({
        conversation: String(body.conv || '').slice(0, 32),
        turn: history.filter((m) => m.role === 'user').length,
        page: String(body.page || '').slice(0, 300),
        question: history[history.length - 1].content,
        answer: String(reply || '').slice(0, 4000),
      }),
    });
  } catch (err) {
    console.error('[chat] journal impossible :', err?.name, err?.message);
  } finally {
    clearTimeout(timer);
  }
}

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Méthode non autorisée' });

  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'inconnue';
  if (limited(ip)) {
    return res.status(429).json({ reply: "Vous avez posé beaucoup de questions d'un coup. Pour aller plus loin, [réservez un appel](https://msd-media.com/reserver-un-appel/) avec Maxens." });
  }

  let body = req.body;
  if (typeof body === 'string') {
    try { body = JSON.parse(body); } catch { body = {}; }
  }
  const messages = Array.isArray(body?.messages) ? body.messages : [];
  const history = messages
    .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string')
    .slice(-10)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1000) }));
  if (!history.length || history[history.length - 1].role !== 'user') {
    return res.status(400).json({ error: 'Message manquant' });
  }
  const respond = async (reply) => {
    await logExchange(body, history, reply);
    return res.status(200).json({ reply });
  };
  if (!process.env.GROQ_API_KEY) {
    console.error('[chat] GROQ_API_KEY absente de l\'environnement');
    return respond(FALLBACK);
  }

  try {
    // L'appel n'est proposé que si le visiteur montre une vraie intention (projet, devis, contact),
    // et jamais s'il l'a déjà été dans les 3 dernières réponses.
    const lastUser = history[history.length - 1].content;
    const intent = BOOKING_INTENT.test(lastUser);
    const recentBooking = history.filter((m) => m.role === 'assistant').slice(-3).some((m) => /cal\.com|reserver-un-appel/.test(m.content));
    const allowBooking = intent && !recentBooking;
    const priceAsked = PRICE_INTENT.test(lastUser);
    const hint = [allowBooking ? BOOKING_HINT.allowed : BOOKING_HINT.never, priceAsked ? '' : PRICE_HINT].filter(Boolean).join('\n');

    // On essaie les modèles un par un : quota atteint (429) ou modèle introuvable (404) → modèle suivant.
    let models = available || PREFERRED;
    let r;
    for (let i = 0; i < models.length && i < 4; i++) {
      r = await ask(models[i], history, hint);
      if (r.ok || r.status === 401) break;
      console.error(`[chat] ${models[i]} : HTTP ${r.status} ${(await r.text()).slice(0, 200)}`);
      if (r.status === 404 && !available) { models = await availableModels(); i = -1; if (!models.length) break; }
    }
    if (!r.ok) {
      if (!r.bodyUsed) console.error(`[chat] Groq : HTTP ${r.status} ${(await r.text()).slice(0, 300)}`);
      return respond(FALLBACK);
    }
    const data = await r.json();
    // Certains modèles (Qwen, DeepSeek) écrivent leur raisonnement entre balises <think> : on le retire.
    const reply = data?.choices?.[0]?.message?.content
      ?.replace(/<think>[\s\S]*?<\/think>/g, '')
      .replace(/[\u2010\u2011\u2012]/g, '-') // tirets insécables de gpt-oss
      .replace(/\s+[\u2013\u2014]\s+/g, ', ') // tirets cadratins entre deux mots
      .replace(/[\u202f\u00a0]/g, ' ')
      .replace(/[ \t]*:[ \t]+-[ \t]+/g, ' :\n- ') // liste écrite sur une seule ligne → une ligne par élément
      .replace(/[ \t]{2,}-[ \t]+/g, '\n- ')
      .replace(/cod[ée]e?s?\s+(à|a)\s+la\s+main|fait(e?s?)\s+main/gi, 'sur mesure')
      .trim()
      .replace(/^(Bien sûr|Absolument|Tout à fait|Excellente question)\s*[.!,]\s*/i, '')
      .replace(/^./, (c) => c.toUpperCase());
    // Filet de sécurité : si l'appel ne devait pas être proposé, on retire les phrases qui contiennent le lien.
    // Même chose pour les montants quand aucun prix n'a été demandé.
    const banned = [
      !allowBooking && /cal\.com|réserv\w* un appel|book a call/i,
      !priceAsked && /\d[\d\s.,]*\s?(€|euros?)|€\s?\d/i,
    ].filter(Boolean);
    // Ligne par ligne pour garder les listes et les retours à la ligne, phrase par phrase dans chaque ligne.
    const cleaned = !banned.length || !reply ? reply : reply
      .split('\n')
      .map((line) => line.split(/(?<=[.!?])\s+/).filter((part) => !banned.some((re) => re.test(part))).join(' '))
      .filter((line, i, all) => line.trim() || (i > 0 && all[i - 1].trim()))
      .join('\n')
      .trim();
    return respond(cleaned || reply || FALLBACK);
  } catch (err) {
    console.error('[chat] appel Groq impossible :', err?.name, err?.message);
    return respond(FALLBACK);
  }
}
