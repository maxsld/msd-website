// AI referrer detection — fires on every page, no consent needed
(function(){
  var AI_SOURCES = {
    'perplexity.ai':'perplexity','chatgpt.com':'chatgpt','chat.openai.com':'chatgpt',
    'claude.ai':'claude','gemini.google.com':'gemini','bard.google.com':'gemini',
    'copilot.microsoft.com':'copilot','bing.com/chat':'copilot',
    'you.com':'you','phind.com':'phind','deepseek.com':'deepseek'
  };
  var ref = document.referrer, aiSource = null;
  for (var d in AI_SOURCES) { if (ref.indexOf(d) !== -1) { aiSource = AI_SOURCES[d]; break; } }
  window.dataLayer = window.dataLayer || [];
  if (aiSource) {
    window.dataLayer.push({ event: 'ai_referral', ai_source: aiSource, referrer: ref });
    sessionStorage.setItem('_msd_ai_source', aiSource);
  }
  window._msdAiSource = aiSource;
})();

// Tracking analytics (GTM + dataLayer + attribution + CTA + forms + engagement + booking + optional heatmap)
(function () {
  window.dataLayer = window.dataLayer || [];

  const GTM_CONTAINER_ID = "GTM-P28B6QRF";
  const CLARITY_PROJECT_ID =
    window.MSD_CLARITY_PROJECT_ID ||
    document.documentElement.getAttribute("data-clarity-project-id") ||
    (document.querySelector('meta[name="msd-clarity-id"]') || {}).content ||
    "";
  const PAGE_ENTERED_AT = Date.now();
  const SCROLL_STEPS = [25, 50, 75, 90];
  const reachedScrollSteps = new Set();
  let exitTracked = false;
  let bookingCompletedTracked = false;

  const toText = (value) =>
    String(value || "")
      .replace(/\s+/g, " ")
      .trim()
      .slice(0, 160);

  const getPageType = () => {
    const path = window.location.pathname || "/";
    if (path === "/" || path === "/index.html") return "home";
    if (path.includes("/contact/")) return "contact";
    if (path.includes("/blog/")) return "blog";
    if (/^\/realisations\/[^/]+\//.test(path)) return "case_study";
    if (path === "/creation-landing-page/") return "landing_page_service";
    if (path.includes("/confirmation-contact/")) return "confirmation_contact";
    if (path.includes("/confirmation-reservation-appel/")) return "confirmation_booking";
    return "other";
  };

  const getSectionLabel = (node) => {
    const section = node ? node.closest("section, header, footer, main, nav") : null;
    if (!section) return "unknown";
    return (
      section.getAttribute("id") ||
      toText(section.getAttribute("aria-label")) ||
      toText(section.className) ||
      section.tagName.toLowerCase()
    );
  };

  const ensureGtmLoaded = () => {
    if (!GTM_CONTAINER_ID) return;
    const hasScript = Boolean(
      document.querySelector(`script[src*="googletagmanager.com/gtm.js?id=${GTM_CONTAINER_ID}"]`)
    );
    const hasRuntime = Boolean(window.google_tag_manager && window.google_tag_manager[GTM_CONTAINER_ID]);
    if (hasScript || hasRuntime) return;

    window.dataLayer.push({
      "gtm.start": Date.now(),
      event: "gtm.js"
    });

    const script = document.createElement("script");
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtm.js?id=${GTM_CONTAINER_ID}`;
    document.head.appendChild(script);
  };

  // Evenements de conversion relayes vers GA4. Les autres (scroll, temps passe,
  // page_view) sont deja couverts par la mesure amelioree de GA4 : on ne les
  // duplique pas, ca consommerait du quota pour rien.
  // Les parametres link_text / link_url / link_id / percent_scrolled sont des
  // noms predefinis par GA4 : ils remplissent directement les dimensions
  // linkText, linkUrl, linkId et percentScrolled, lisibles par l'API Data sans
  // creer de dimension personnalisee.
  const GA4_FORWARDED = new Set([
    "cta_click",
    "booking_intent",
    "booking_completed",
    "form_submit_attempt",
    "lead_submit_attempt",
    "lead_submit_success",
    "lead_submit_error",
    "lead_confirmed",
    "msd_click",
    "section_view",
    "scroll_depth",
    "form_start",
    "form_abandon",
    "faq_open",
    "video_play",
    "ai_referral",
    "chat_open",
    "chat_message"
  ]);

  // GA4 (gtag.js) n'est charge qu'apres consentement cookie : on tamponne les
  // evenements emis avant, puis on vide la file des que gtag devient disponible.
  const ga4Buffer = [];
  let ga4FlushTimer = null;

  const ga4Params = (payload) => {
    const out = {};
    Object.keys(payload).forEach((key) => {
      const clean = String(key).slice(0, 40);
      const value = payload[key];
      if (value === null || value === undefined || value === "") return;
      out[clean] = typeof value === "string" ? value.slice(0, 100) : value;
    });
    return out;
  };

  const sendToGa4 = (eventName, payload) => {
    if (typeof window.gtag === "function") {
      window.gtag("event", eventName, ga4Params(payload));
      return;
    }
    if (ga4Buffer.length < 40) ga4Buffer.push([eventName, payload]);
    if (ga4FlushTimer) return;
    ga4FlushTimer = setInterval(() => {
      if (typeof window.gtag !== "function") return;
      clearInterval(ga4FlushTimer);
      ga4FlushTimer = null;
      ga4Buffer.splice(0).forEach(([name, data]) => window.gtag("event", name, ga4Params(data)));
    }, 1000);
  };

  const pushTrack = (eventName, payload = {}) => {
    const data = {
      event_source: "msd_site",
      page_path: window.location.pathname,
      page_title: document.title,
      page_type: getPageType(),
      ...(window.msdAttribution ? {
        acquisition_source: window.msdAttribution().last.source,
        acquisition_medium: window.msdAttribution().last.medium,
        acquisition_landing: window.msdAttribution().last.landing
      } : {}),
      ...payload
    };
    window.dataLayer.push({ event: eventName, ...data });
    if (GA4_FORWARDED.has(eventName)) sendToGa4(eventName, data);
  };

  window.msdTrack = pushTrack;

  // GTM tire 290 Ko avec gtag. Le charger au premier rendu sature le lien sur
  // mobile alors qu'aucune mesure n'est perdue a l'attendre : pushTrack met les
  // evenements en file et les rejoue des que le conteneur est la. On part donc
  // a la premiere interaction, ou a la premiere accalmie du navigateur.
  const scheduleGtm = () => {
    const wakeEvents = ["pointerdown", "scroll", "keydown", "touchstart"];
    let started = false;
    // GTM declenche Clarity et GA4 : il ne se charge qu'apres acceptation des
    // cookies (CNIL). Tant que le visiteur n'a pas repondu, on surveille sa
    // decision ; s'il refuse, GTM ne se charge pas.
    const consentState = () => {
      try {
        return window.localStorage.getItem("msd_cookie_consent");
      } catch (_) {
        return null;
      }
    };
    const loadWhenConsented = () => {
      const consent = consentState();
      if (consent === "accepted") {
        ensureGtmLoaded();
        return;
      }
      if (consent === "refused") return;
      const watcher = setInterval(() => {
        const next = consentState();
        if (next === "accepted") {
          clearInterval(watcher);
          ensureGtmLoaded();
        } else if (next === "refused") {
          clearInterval(watcher);
        }
      }, 1000);
      setTimeout(() => clearInterval(watcher), 600000);
    };
    const start = () => {
      if (started) return;
      started = true;
      wakeEvents.forEach((evt) => window.removeEventListener(evt, start));
      loadWhenConsented();
    };
    wakeEvents.forEach((evt) => window.addEventListener(evt, start, { passive: true }));
    if ("requestIdleCallback" in window) {
      window.requestIdleCallback(start, { timeout: 3500 });
    } else {
      setTimeout(start, 2500);
    }
  };
  scheduleGtm();

  const query = new URLSearchParams(window.location.search || "");

  // ── Attribution : d'ou vient le visiteur ─────────────────────────────────
  // Un "contact" = une arrivee avec UTM ou depuis un autre site. Le dernier
  // contact vit en sessionStorage (le temps de la visite) ; le premier contact
  // n'est garde en localStorage qu'apres consentement cookie. Les deux sont
  // joints aux formulaires pour savoir d'ou vient chaque demande.
  const safeStorage = (store) => {
    try {
      const probe = "__msd";
      store.setItem(probe, "1");
      store.removeItem(probe);
      return store;
    } catch (_) {
      return null;
    }
  };
  const session = safeStorage(window.sessionStorage);
  const local = safeStorage(window.localStorage);
  const readJson = (store, key) => {
    if (!store) return null;
    try {
      return JSON.parse(store.getItem(key) || "null");
    } catch (_) {
      return null;
    }
  };

  const referrerHost = (() => {
    try {
      const host = new URL(document.referrer).hostname.replace(/^www\./, "");
      return host === window.location.hostname.replace(/^www\./, "") ? "" : host;
    } catch (_) {
      return "";
    }
  })();

  const currentTouch = (() => {
    const utmSource = query.get("utm_source") || "";
    if (!utmSource && !referrerHost) return null;
    return {
      source: utmSource || referrerHost,
      medium: query.get("utm_medium") || (/google\.|bing\.|duckduckgo|qwant|ecosia|yahoo\./.test(referrerHost) ? "organic" : "referral"),
      campaign: query.get("utm_campaign") || "",
      content: query.get("utm_content") || "",
      term: query.get("utm_term") || "",
      landing: window.location.pathname,
      date: new Date().toISOString().slice(0, 10)
    };
  })();

  if (currentTouch && session) session.setItem("msd_attr_last", JSON.stringify(currentTouch));
  const lastTouch =
    readJson(session, "msd_attr_last") ||
    { source: "(direct)", medium: "(none)", campaign: "", content: "", term: "", landing: window.location.pathname, date: new Date().toISOString().slice(0, 10) };
  if (session && !session.getItem("msd_attr_last")) session.setItem("msd_attr_last", JSON.stringify(lastTouch));

  const hasConsent = () => {
    try {
      return window.localStorage.getItem("msd_cookie_consent") === "accepted";
    } catch (_) {
      return false;
    }
  };
  if (local && hasConsent() && !local.getItem("msd_attr_first")) {
    local.setItem("msd_attr_first", JSON.stringify(lastTouch));
  }

  const touchLabel = (touch) =>
    touch ? [touch.source, touch.medium, touch.campaign].filter(Boolean).join(" / ") : "";

  window.msdAttribution = () => ({
    last: readJson(session, "msd_attr_last") || lastTouch,
    first: hasConsent() ? readJson(local, "msd_attr_first") : null
  });

  pushTrack("msd_page_view", {
    referrer: document.referrer || "(direct)",
    utm_source: query.get("utm_source") || "",
    utm_medium: query.get("utm_medium") || "",
    utm_campaign: query.get("utm_campaign") || "",
    utm_term: query.get("utm_term") || "",
    utm_content: query.get("utm_content") || ""
  });

  // ai_referral est deja pousse dans le dataLayer en tete de fichier (et par le
  // bloc inline des pages) : on ne le relaie qu'a GA4, sans doublon pour GTM.
  if (window._msdAiSource) {
    sendToGa4("ai_referral", { ai_source: window._msdAiSource, page_path: window.location.pathname });
  }

  // Champs caches ajoutes aux formulaires : chaque demande recue indique la
  // source de la visite. Aucune donnee saisie par le visiteur n'est lue.
  const attachAttribution = (form) => {
    if (form.dataset.msdAttribution) return;
    form.dataset.msdAttribution = "1";
    const { last, first } = window.msdAttribution();
    const fields = {
      source_visite: touchLabel(last),
      page_entree: last.landing || "",
      contenu_utm: [last.content, last.term].filter(Boolean).join(" / "),
      premier_contact: first ? `${touchLabel(first)} (${first.date}, ${first.landing})` : "",
      page_formulaire: window.location.pathname
    };
    Object.keys(fields).forEach((name) => {
      if (!fields[name] || form.querySelector(`input[name="${name}"]`)) return;
      const input = document.createElement("input");
      input.type = "hidden";
      input.name = name;
      input.value = fields[name].slice(0, 200);
      form.appendChild(input);
    });
  };

  // ── Entonnoir des formulaires : debut, abandon ───────────────────────────
  // Seuls le nom du champ et l'identifiant du formulaire sont envoyes, jamais
  // la valeur saisie.
  const formState = new WeakMap();
  const formLabel = (form) => toText(form.getAttribute("id") || form.getAttribute("name") || "(none)");

  document.addEventListener(
    "focusin",
    (event) => {
      const field = event.target;
      if (!field || !field.form || field.type === "hidden") return;
      const form = field.form;
      const state = formState.get(form) || { started: false, submitted: false, lastField: "" };
      state.lastField = toText(field.getAttribute("name") || field.getAttribute("id") || field.tagName.toLowerCase());
      if (!state.started) {
        state.started = true;
        pushTrack("form_start", { form_id: formLabel(form), field_name: state.lastField, link_text: state.lastField, link_id: formLabel(form) });
      }
      formState.set(form, state);
    },
    true
  );

  document.addEventListener(
    "submit",
    (event) => {
      const state = formState.get(event.target);
      if (state) state.submitted = true;
    },
    true
  );

  window.addEventListener("pagehide", () => {
    document.querySelectorAll("form").forEach((form) => {
      const state = formState.get(form);
      if (state && state.started && !state.submitted) {
        pushTrack("form_abandon", { form_id: formLabel(form), field_name: state.lastField, link_text: state.lastField, link_id: formLabel(form) });
      }
    });
  });

  // ── Sections vues ────────────────────────────────────────────────────────
  // Une section compte comme vue quand 40 % de sa surface reste a l'ecran au
  // moins une seconde. Une seule fois par section et par page.
  const observeSections = () => {
    if (!("IntersectionObserver" in window)) return;
    const seen = new Set();
    const timers = new Map();
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          const id = entry.target.getAttribute("id");
          if (seen.has(id)) return;
          if (entry.isIntersecting) {
            timers.set(
              id,
              setTimeout(() => {
                seen.add(id);
                observer.unobserve(entry.target);
                pushTrack("section_view", { section: id, link_id: id });
              }, 1000)
            );
          } else if (timers.has(id)) {
            clearTimeout(timers.get(id));
            timers.delete(id);
          }
        });
      },
      { threshold: 0.4 }
    );
    document.querySelectorAll("section[id], footer[id]").forEach((node) => observer.observe(node));
  };

  const onReady = (fn) => {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn);
    else fn();
  };

  onReady(() => {
    document.querySelectorAll("form").forEach(attachAttribution);
    observeSections();

    document.addEventListener(
      "toggle",
      (event) => {
        const details = event.target;
        if (!(details instanceof HTMLDetailsElement) || !details.open) return;
        const summary = details.querySelector("summary");
        pushTrack("faq_open", {
          link_text: toText(summary ? summary.textContent : ""),
          link_id: getSectionLabel(details)
        });
      },
      true
    );

    // Les videos en lecture automatique (muettes) demarrent seules : on ne
    // compte que les vraies actions du visiteur, lecture manuelle ou son active.
    document.querySelectorAll("video").forEach((video, idx) => {
      const label = toText(video.getAttribute("aria-label") || video.getAttribute("title") || `video_${idx + 1}`);
      const emit = (action) => {
        if (video.dataset.msdVideoTracked) return;
        video.dataset.msdVideoTracked = "1";
        pushTrack("video_play", { link_id: getSectionLabel(video), link_text: label, video_action: action });
      };
      video.addEventListener("play", () => {
        if (!video.autoplay) emit("lecture");
      });
      video.addEventListener("volumechange", () => {
        if (!video.muted) emit("son_active");
      });
    });
  });

  const trackExit = (reason) => {
    if (exitTracked) return;
    exitTracked = true;
    const timeOnPageSeconds = Math.max(1, Math.round((Date.now() - PAGE_ENTERED_AT) / 1000));
    pushTrack("time_on_page", { time_on_page_seconds: timeOnPageSeconds, leave_reason: reason });
  };

  window.addEventListener(
    "scroll",
    () => {
      const doc = document.documentElement;
      const maxScrollable = doc.scrollHeight - window.innerHeight;
      if (maxScrollable <= 0) return;
      const percent = Math.round((window.scrollY / maxScrollable) * 100);
      SCROLL_STEPS.forEach((step) => {
        if (percent >= step && !reachedScrollSteps.has(step)) {
          reachedScrollSteps.add(step);
          pushTrack("scroll_depth", { scroll_percent: step, percent_scrolled: step });
        }
      });
    },
    { passive: true }
  );

  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "hidden") {
      trackExit("hidden");
    }
  });

  window.addEventListener("beforeunload", () => trackExit("beforeunload"));

  document.addEventListener(
    "click",
    (event) => {
      const target = event.target.closest("a, button");
      if (!target) return;

      const href = target.getAttribute("href") || "";
      const text = toText(target.textContent || target.getAttribute("aria-label") || target.getAttribute("title"));
      const classes = toText(target.className);
      const ctaLocation = getSectionLabel(target);
      // Réservation : la page /reserver-un-appel/ (et son ancre #creneau), ou Cal.com en direct
      const isBooking = /cal\.com|\/reserver-un-appel|^#creneau$/i.test(href);
      const isWhatsApp = /wa\.me/i.test(href);
      const isEmail = href.startsWith("mailto:");
      const isPhone = href.startsWith("tel:");
      const isSubmitButton = target.tagName === "BUTTON" && target.getAttribute("type") === "submit";

      // Tous les clics, CTA ou non : liens du menu, cartes de realisations,
      // liens internes et sortants. link_id porte la section de la page.
      const isOutbound = (() => {
        try {
          const url = new URL(href, window.location.href);
          return /^https?:$/.test(url.protocol) && url.hostname.replace(/^www\./, "") !== window.location.hostname.replace(/^www\./, "");
        } catch (_) {
          return false;
        }
      })();
      pushTrack("msd_click", {
        link_text: text || toText(target.getAttribute("aria-label")) || "(no_text)",
        link_url: href.startsWith("#") ? `${window.location.pathname}${href}` : href,
        link_id: ctaLocation,
        outbound: isOutbound ? "true" : "false"
      });

      const isStyledCta =
        target.matches(".contact-button, .hero__btn, .whatsapp-nav-button, .realisations-cta") ||
        /cta|hero__btn|contact-button|whatsapp/i.test(classes);

      if (!isBooking && !isWhatsApp && !isEmail && !isPhone && !isSubmitButton && !isStyledCta) {
        return;
      }

      let ctaKind = "generic";
      if (isBooking) ctaKind = "booking";
      else if (isWhatsApp) ctaKind = "whatsapp";
      else if (isEmail) ctaKind = "email";
      else if (isPhone) ctaKind = "phone";
      else if (isSubmitButton) ctaKind = "form_submit_button";

      pushTrack("cta_click", {
        cta_kind: ctaKind,
        cta_text: text || "(no_text)",
        cta_href: href || "",
        cta_location: ctaLocation
      });

      if (isBooking) {
        pushTrack("booking_intent", {
          provider: "cal",
          cta_text: text || "(no_text)",
          cta_location: ctaLocation
        });
      }
    },
    true
  );

  document.addEventListener(
    "submit",
    (event) => {
      const form = event.target;
      if (!(form instanceof HTMLFormElement)) return;
      const formId = toText(form.getAttribute("id") || "");
      const formName = toText(form.getAttribute("name") || "");
      const formAction = form.getAttribute("action") || window.location.pathname;
      const isContactForm = formId === "contact-form";

      pushTrack("form_submit_attempt", {
        form_id: formId || "(none)",
        form_name: formName || "(none)",
        form_action: formAction,
        form_method: (form.getAttribute("method") || "get").toLowerCase(),
        form_location: getSectionLabel(form)
      });

      if (isContactForm) {
        pushTrack("lead_submit_attempt", { form_id: "contact-form" });
      }
    },
    true
  );

  const emitBookingCompleted = (source) => {
    if (bookingCompletedTracked) return;
    bookingCompletedTracked = true;
    pushTrack("booking_completed", { provider: "cal", source });
  };

  window.addEventListener("message", (event) => {
    let hostname = "";
    try {
      hostname = new URL(event.origin).hostname;
    } catch (_) {
      return;
    }
    if (hostname !== "cal.com" && !hostname.endsWith(".cal.com")) return;

    const rawData = event.data;
    const dataText = toText(
      typeof rawData === "string" ? rawData : JSON.stringify(rawData || {})
    ).toLowerCase();

    if (
      dataText.includes("bookingsuccessful") ||
      dataText.includes("booking_successful") ||
      dataText.includes("bookingconfirmed") ||
      dataText.includes("booking_confirmed")
    ) {
      emitBookingCompleted("embed_message");
    }
  });

  const observeBookingIframes = () => {
    const bookingIframes = document.querySelectorAll('iframe[src*="cal.com"], iframe[data-src*="cal.com"]');
    bookingIframes.forEach((iframe, idx) => {
      const emitLoaded = () => {
        pushTrack("booking_loaded", {
          provider: "cal",
          embed_slot: idx + 1,
          embed_src: iframe.getAttribute("src") || iframe.getAttribute("data-src") || ""
        });
      };

      if (iframe.getAttribute("src")) {
        iframe.addEventListener("load", emitLoaded, { once: true });
        return;
      }

      const observer = new MutationObserver(() => {
        if (!iframe.getAttribute("src")) return;
        observer.disconnect();
        iframe.addEventListener("load", emitLoaded, { once: true });
      });
      observer.observe(iframe, { attributes: true, attributeFilter: ["src"] });
    });
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", observeBookingIframes);
  } else {
    observeBookingIframes();
  }

  if (window.location.pathname.includes("/confirmation-reservation-appel/")) {
    emitBookingCompleted("confirmation_page");
  }
  if (window.location.pathname.includes("/confirmation-contact/")) {
    pushTrack("lead_confirmed", { form_id: "contact-form", source: "confirmation_page" });
  }

  // Clarity enregistre les sessions : il ne doit demarrer qu'apres consentement,
  // au meme titre que GA4. Si le visiteur n'a pas encore repondu, on attend sa
  // decision plutot que de charger le tag immediatement.
  if (CLARITY_PROJECT_ID) {
    let clarityStarted = false;

    const startClarity = () => {
      if (clarityStarted) return;
      clarityStarted = true;
      (function (c, l, a, r, i, t, y) {
        c[a] =
          c[a] ||
          function () {
            (c[a].q = c[a].q || []).push(arguments);
          };
        t = l.createElement(r);
        t.async = 1;
        t.src = "https://www.clarity.ms/tag/" + i;
        y = l.getElementsByTagName(r)[0];
        y.parentNode.insertBefore(t, y);
      })(window, document, "clarity", "script", CLARITY_PROJECT_ID);
      pushTrack("heatmap_loaded", { provider: "clarity" });
    };

    const readConsent = () => {
      try {
        return localStorage.getItem("msd_cookie_consent");
      } catch (_) {
        return null;
      }
    };

    if (readConsent() === "accepted") {
      startClarity();
    } else if (readConsent() !== "refused") {
      // Le visiteur n'a pas encore tranche : on surveille sa reponse, sans
      // depasser deux minutes pour ne pas laisser tourner un intervalle.
      const watcher = setInterval(() => {
        const consent = readConsent();
        if (consent === "accepted") {
          clearInterval(watcher);
          startClarity();
        } else if (consent === "refused") {
          clearInterval(watcher);
        }
      }, 1000);
      setTimeout(() => clearInterval(watcher), 120000);
    }
  }
})();

// Défilement doux pour les ancres internes
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener("click", function (e) {
    const href = this.getAttribute("href");
    if (!href || href === "#") return;
    let target;
    try { target = document.querySelector(href); } catch (_) { return; }
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth" });
    }
  });
});

// Animations d’apparition désactivées (fade/opacity)

// Controles personnalises pour la video hero
  // Libelles video adaptes a la langue de la page (/en/ est pre-rendu en anglais).
  const isEN = document.documentElement.lang === "en";
  const T_SOUND_ON = isEN ? "Enable sound" : "Activer le son";
  const T_SOUND_OFF = isEN ? "Mute" : "Couper le son";
document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.querySelector(".navbar");
  const navMenus = document.querySelectorAll("[data-nav-menu]");
  const langSelects = document.querySelectorAll("[data-lang-select], #lang-select");
  const i18nTargets = document.querySelectorAll("[data-i18n]");
  const heroLead = document.querySelector("[data-hero-lead]");
  const heroWordWrap = document.querySelector(".hero__title-word-wrap");
  const heroWord = document.querySelector("[data-hero-word]");
  let heroWordIntervalId = null;
  let heroWordIndex = 0;
  let heroWordLang = "fr";

  const heroWordSets = {
    fr: {
      lead: "On fait des sites web et des landing pages",
      words: ["inoubliables.", "mémorables.", "performants.", "captivants."]
    },
    en: {
      lead: "We build websites and landing pages",
      words: ["unforgettable.", "striking.", "elegant.", "high-converting.", "memorable."]
    }
  };

  let translations = { fr: {}, en: {} };
  let translationsReady = false;

  const LANGUAGE_COOKIE_KEY = "msd_site_lang";
  const LANGUAGE_STORAGE_KEY = "msd_site_lang";
  const ONE_YEAR_SECONDS = 60 * 60 * 24 * 365;

  const setCookie = (name, value, maxAgeSeconds) => {
    document.cookie = `${name}=${encodeURIComponent(value)}; path=/; max-age=${maxAgeSeconds}; SameSite=Lax`;
  };

  const getCookie = (name) => {
    const prefix = `${name}=`;
    const cookies = document.cookie ? document.cookie.split("; ") : [];
    for (const cookie of cookies) {
      if (cookie.startsWith(prefix)) {
        return decodeURIComponent(cookie.slice(prefix.length));
      }
    }
    return "";
  };

  const normalizeLang = (raw) => {
    const value = String(raw || "").toLowerCase().trim();
    if (value === "en" || value.startsWith("en-")) return "en";
    if (value === "fr" || value.startsWith("fr-")) return "fr";
    return "";
  };

  const saveLanguagePreference = (lang) => {
    const normalizedLang = normalizeLang(lang) || "fr";
    setCookie(LANGUAGE_COOKIE_KEY, normalizedLang, ONE_YEAR_SECONDS);
    try {
      window.localStorage.setItem(LANGUAGE_STORAGE_KEY, normalizedLang);
    } catch (_) {}
  };

  const readLanguagePreference = () => {
    const cookieLang = normalizeLang(getCookie(LANGUAGE_COOKIE_KEY));
    if (cookieLang) return cookieLang;
    try {
      const storedLang = normalizeLang(window.localStorage.getItem(LANGUAGE_STORAGE_KEY) || "");
      if (storedLang) return storedLang;
    } catch (_) {}
    return "";
  };

  const stopHeroWordRotation = () => {
    if (heroWordIntervalId) {
      clearInterval(heroWordIntervalId);
      heroWordIntervalId = null;
    }
  };

  const renderHeroWord = (entry) => {
    if (typeof entry === "string") return entry;
    const label = String(entry?.label || "");
    const logo = String(entry?.logo || "");
    if (!label && !logo) return "";
    if (!logo) return label;
    return `<span class="hero__title-word-entry"><img class="hero__title-word-logo" src="${logo}" alt="${label} logo" loading="eager" decoding="async"><span class="hero__title-word-label">${label}</span></span>`;
  };

  const measureHeroWordWidth = (word) => {
    if (!heroWord || !heroWordWrap) return 0;

    const ruler = document.createElement("span");
    ruler.style.position = "absolute";
    ruler.style.visibility = "hidden";
    ruler.style.pointerEvents = "none";
    ruler.style.whiteSpace = "nowrap";

    const computed = window.getComputedStyle(heroWord);
    ruler.style.fontFamily = computed.fontFamily;
    ruler.style.fontSize = computed.fontSize;
    ruler.style.fontWeight = computed.fontWeight;
    ruler.style.letterSpacing = computed.letterSpacing;
    ruler.style.textTransform = computed.textTransform;

    document.body.appendChild(ruler);

    ruler.innerHTML = renderHeroWord(word);
    const width = Math.ceil(ruler.getBoundingClientRect().width) + 2;
    ruler.remove();
    return width;
  };

  const swapHeroWord = (nextWord, animate = true) => {
    if (!heroWord || !heroWordWrap) return;
    const nextWidth = measureHeroWordWidth(nextWord);
    if (nextWidth) {
      heroWordWrap.style.width = `${nextWidth}px`;
    }

    if (!animate || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      heroWord.innerHTML = renderHeroWord(nextWord);
      heroWord.classList.remove("is-leaving", "is-entering");
      return;
    }

    heroWord.classList.remove("is-entering");
    heroWord.classList.add("is-leaving");

    window.setTimeout(() => {
      heroWord.innerHTML = renderHeroWord(nextWord);
      heroWord.classList.remove("is-leaving");
      heroWord.classList.add("is-entering");

      window.setTimeout(() => {
        heroWord.classList.remove("is-entering");
      }, 460);
    }, 180);
  };

  const startHeroWordRotation = (lang) => {
    const wordSet = heroWordSets[lang] || heroWordSets.fr;
    if (!heroLead || !heroWord || !wordSet.words.length) return;

    stopHeroWordRotation();
    heroWordLang = lang;
    heroWordIndex = 0;
    // Ne réécrit le DOM que si le contenu change : une écriture identique
    // au DOMContentLoaded repeint le H1 et repousse le LCP de plusieurs secondes.
    if (heroLead.textContent !== wordSet.lead) {
      heroLead.textContent = wordSet.lead;
    }
    const isMobileView = window.matchMedia("(max-width: 768px)").matches;

    // Un seul mot (FR) : le HTML statique est déjà correct, aucune écriture.
    if (wordSet.words.length < 2) {
      const staticHtml = renderHeroWord(wordSet.words[0]);
      if (heroWord.innerHTML !== staticHtml) {
        heroWord.innerHTML = staticHtml;
      }
      if (heroWordWrap.style.width) heroWordWrap.style.width = "";
      return;
    }

    swapHeroWord(wordSet.words[heroWordIndex], false);

    // Sur mobile on garde le mot fixe pour éviter tout décalage de page.
    if (isMobileView) {
      heroWordWrap.style.width = "auto";
      return;
    }

    heroWordIntervalId = window.setInterval(() => {
      if (heroWordLang !== lang) return;
      heroWordIndex = (heroWordIndex + 1) % wordSet.words.length;
      swapHeroWord(wordSet.words[heroWordIndex], true);
    }, 2300);
  };

  // Sélecteur du header (refonte 2026) : le bouton reprend le drapeau et le code de la langue affichée.
  const syncLangSwitch = (lang) => {
    document.querySelectorAll("[data-lang-switch]").forEach((sw) => {
      const current = sw.querySelector(`a[data-lang="${lang}"]`);
      const btn = sw.querySelector("button");
      if (current && btn) btn.innerHTML = current.innerHTML;
      sw.querySelectorAll("a[data-lang]").forEach((a) => {
        if (a === current) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });
    });
  };

  const setLanguage = (lang) => {
    const dict = translations[lang];
    document.documentElement.lang = lang;
    langSelects.forEach((select) => {
      if (select.value !== lang) select.value = lang;
    });
    syncLangSwitch(lang);

    if (dict) {
      i18nTargets.forEach((node) => {
        const key = node.dataset.i18n;
        if (!key || !dict[key]) return;
        node.innerHTML = dict[key];
      });
    }
    startHeroWordRotation(lang);
  };

  const getRequestedLanguage = () => {
    const forcedLang = normalizeLang(window.__MSD_FORCE_LANG__);
    if (forcedLang) return forcedLang;

    if (/^\/en(?:\/|$)/i.test(window.location.pathname)) return "en";
    return "fr";
  };

  // Sur /en/, l'URL fait autorite : elle prime sur la preference stockee.
  const pathLang = getRequestedLanguage();
  const preferredLang = pathLang === "en" ? "en" : (readLanguagePreference() || "fr");

  // La home dispose d'une vraie version anglaise pre-rendue (/en/) : on y navigue
  // au lieu de traduire cote client, pour que Google indexe les deux versions.
  const isHome = /^\/(?:en\/?)?$/i.test(window.location.pathname);

  // Rendu FR immédiat (déjà dans le HTML statique), aucune traduction distante requise pour ça.
  document.documentElement.lang = preferredLang;
  startHeroWordRotation(preferredLang);

  // Traductions humaines chargées depuis un fichier unique (plus de Google Translate).
  const loadTranslations = () => {
    if (translationsReady) return Promise.resolve(translations);
    return fetch("/assets/i18n/translations.json")
      .then((res) => (res.ok ? res.json() : { fr: {}, en: {} }))
      .then((data) => {
        translations = data;
        translationsReady = true;
        return translations;
      })
      .catch(() => translations);
  };

  if (i18nTargets.length) {
    if (preferredLang !== "fr") {
      loadTranslations().then(() => setLanguage(preferredLang));
    }
  }

  langSelects.forEach((select) => {
    select.value = preferredLang;
    select.addEventListener("change", () => {
      const nextLang = normalizeLang(select.value) || "fr";
      saveLanguagePreference(nextLang);
      if (isHome) {
        window.location.assign(nextLang === "en" ? "/en/" : "/");
        return;
      }
      if (nextLang === "fr") {
        window.location.reload();
        return;
      }
      loadTranslations().then(() => setLanguage(nextLang));
    });
  });

  // Même logique pour les liens du sélecteur du header : la home a une vraie page /en/,
  // les autres pages se traduisent sur place.
  document.querySelectorAll("[data-lang-switch] a[data-lang]").forEach((link) => {
    link.addEventListener("click", (event) => {
      const nextLang = normalizeLang(link.dataset.lang) || "fr";
      saveLanguagePreference(nextLang);
      // Page qui a sa propre version dans l'autre langue (accueil, Munich) : on y va.
      if (isHome || new URL(link.href).pathname !== window.location.pathname) return;
      event.preventDefault();
      if (nextLang === "fr") {
        window.location.reload();
        return;
      }
      loadTranslations().then(() => setLanguage(nextLang));
    });
  });
  syncLangSwitch(preferredLang);

  const isProjectPreviewOpen = () => Boolean(document.querySelector(".project-preview-modal.is-open"));
  const isNavMenuOpen = () => Array.from(navMenus).some((menu) => menu.classList.contains("is-open"));
  const syncBodyScrollLock = () => {
    document.body.style.overflow = isProjectPreviewOpen() || isNavMenuOpen() ? "hidden" : "";
  };

  if (navMenus.length) {
    navMenus.forEach((menu) => {
      const toggleBtn = menu.querySelector("[data-nav-menu-toggle]");
      const closeBtn = menu.querySelector("[data-nav-menu-close]");
      const menuDropdown = menu.querySelector("[data-nav-menu-dropdown]");
      const menuLinks = menuDropdown ? menuDropdown.querySelectorAll("a[href]") : [];

      if (!toggleBtn || !menuDropdown) return;

      const closeMenu = () => {
        if (!menu.classList.contains("is-open")) return;
        menu.classList.remove("is-open");
        toggleBtn.setAttribute("aria-expanded", "false");
        if (navbar) navbar.classList.remove("navbar-menu-open");
        syncBodyScrollLock();
      };

      const openMenu = () => {
        menu.classList.add("is-open");
        toggleBtn.setAttribute("aria-expanded", "true");
        if (navbar) navbar.classList.add("navbar-menu-open");
        syncBodyScrollLock();
      };

      const toggleMenu = () => {
        if (menu.classList.contains("is-open")) {
          closeMenu();
          return;
        }
        openMenu();
      };

      toggleBtn.addEventListener("click", toggleMenu);
      if (closeBtn) closeBtn.addEventListener("click", closeMenu);

      menuLinks.forEach((link) => {
        link.addEventListener("click", closeMenu);
      });

      menuDropdown.addEventListener("click", (event) => {
        if (event.target === menuDropdown) closeMenu();
      });

      document.addEventListener("click", (event) => {
        if (!menu.classList.contains("is-open")) return;
        if (menu.contains(event.target)) return;
        closeMenu();
      });

      document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") closeMenu();
      });
    });
  }

  if (navbar) {
    navbar.classList.remove("is-hidden", "is-visible");
  }

  let wasMobileHeroView = window.matchMedia("(max-width: 768px)").matches;
  window.addEventListener("resize", () => {
    if (!heroWord || !heroWordWrap) return;
    const isMobileHeroView = window.matchMedia("(max-width: 768px)").matches;

    if (isMobileHeroView !== wasMobileHeroView) {
      wasMobileHeroView = isMobileHeroView;
      startHeroWordRotation(heroWordLang);
      return;
    }

    if (isMobileHeroView) {
      heroWordWrap.style.width = "auto";
      return;
    }

    const activeWordSet = heroWordSets[heroWordLang] || heroWordSets.fr;
    const activeEntry = activeWordSet.words[heroWordIndex] || activeWordSet.words[0] || "";
    const currentWidth = measureHeroWordWidth(activeEntry);
    if (currentWidth) {
      heroWordWrap.style.width = `${currentWidth}px`;
    }
  });

  const companyCountEl = document.querySelector("[data-company-count]");
  const animateCompanyCount = () => {
    if (!companyCountEl) return;

    const target = Number(companyCountEl.dataset.target || "30");
    const min = 1;
    const max = Number.isFinite(target) ? Math.max(target, min) : 30;
    const duration = 2600;
    const start = performance.now();

    const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);
    const step = (now) => {
      const progress = Math.min((now - start) / duration, 1);
      const eased = easeOutCubic(progress);
      const value = Math.round(min + (max - min) * eased);
      companyCountEl.textContent = String(value);

      if (progress < 1) {
        requestAnimationFrame(step);
      }
    };

    requestAnimationFrame(step);
  };

  if (companyCountEl) {
    let hasUserScrolled = window.scrollY > 0;
    const markScrolled = () => {
      hasUserScrolled = true;
      window.removeEventListener("scroll", markScrolled);
      window.removeEventListener("wheel", markScrolled);
      window.removeEventListener("touchmove", markScrolled);
    };

    window.addEventListener("scroll", markScrolled, { passive: true });
    window.addEventListener("wheel", markScrolled, { passive: true });
    window.addEventListener("touchmove", markScrolled, { passive: true });

    if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting || !hasUserScrolled) return;
            animateCompanyCount();
            observer.disconnect();
          });
        },
        { threshold: 0.6, rootMargin: "0px 0px -10% 0px" }
      );
      observer.observe(companyCountEl.closest(".hero-companies-proof") || companyCountEl);
    } else {
      const onScrollAnimate = () => {
        const container = companyCountEl.closest(".hero-companies-proof") || companyCountEl;
        const rect = container.getBoundingClientRect();
        const triggerY = window.innerHeight * 0.8;
        if (rect.top > triggerY) return;

        animateCompanyCount();
        window.removeEventListener("scroll", onScrollAnimate);
      };
      window.addEventListener("scroll", onScrollAnimate, { passive: true });
    }
  }

  const logoTracks = document.querySelectorAll(".logo-marquee__track");
  const clientLogos = [
    { src: "https://msd-media.com/assets/img/logo-ultherapy-prime.webp", alt: "Logo Ultherapy Prime", width: 400, height: 126 },
    { src: "https://msd-media.com/assets/img/logo-radiesse-v2.webp", alt: "Logo Radiesse", width: 768, height: 115, className: "logo-marquee__img--radiesse" },
    { src: "https://msd-media.com/assets/img/logos/belotero.svg", alt: "Logo Belotero", width: 313, height: 50, className: "logo-marquee__img--belotero" },
    { src: "https://msd-media.com/assets/img/logo-track5.webp", alt: "Logo Nation", width: 188, height: 53 },
    { src: "https://msd-media.com/assets/img/logo-merz-aesthetics.webp", alt: "Logo Merz Aesthetics", width: 550, height: 48, className: "logo-marquee__img--merz" },
    { src: "https://msd-media.com/assets/img/logos/french-tech-full.webp", alt: "La French Tech", width: 146, height: 220, className: "logo-marquee__img--frenchtech" },
    { src: "https://msd-media.com/assets/img/logo-track6.webp", alt: "Logo Agence 3XL", width: 500, height: 117 },
    { src: "https://msd-media.com/assets/img/logo-track7.webp", alt: "Logo Carroz Sports", width: 1484, height: 160, className: "logo-marquee__img--carroz" },
    { src: "https://msd-media.com/assets/img/logo-track8.webp", alt: "Logo EM Motors", width: 324, height: 160 },
    { src: "https://msd-media.com/assets/img/logo-track9.webp", alt: "Logo Aaru", width: 397, height: 142 }
  ];

  if (logoTracks.length) {
    const buildLogo = ({ src, alt, width, height, className = "" }, isDuplicate = false) => {
      const logo = document.createElement("img");
      logo.className = `logo-marquee__img ${className}`.trim();
      logo.src = src;
      // Dimensions réelles : la place est réservée avant le chargement (pas de décalage).
      logo.width = width;
      logo.height = height;
      logo.alt = isDuplicate ? "" : alt;
      logo.loading = "lazy";
      logo.decoding = "async";
      if (isDuplicate) {
        logo.setAttribute("aria-hidden", "true");
      }
      return logo;
    };

    logoTracks.forEach((logoTrack) => {
      // Les bandeaux déjà remplis dans le HTML (pages construites sur la home) gardent leurs logos.
      if (logoTrack.children.length) return;
      const logos = [
        ...clientLogos.map((logo) => buildLogo(logo)),
        ...clientLogos.map((logo) => buildLogo(logo, true))
      ];
      logoTrack.replaceChildren(...logos);
    });
  }

  const callToast = document.querySelector("[data-call-toast]");
  const callToastCloseBtn = document.querySelector("[data-call-toast-close]");
  const bookingSection = document.querySelector(".booking-section");
  if (callToast) {
    window.setTimeout(() => {
      callToast.classList.add("is-visible");
    }, 10000);
  }
  if (callToast && callToastCloseBtn) {
    callToastCloseBtn.addEventListener("click", () => {
      callToast.classList.remove("is-visible");
    });
  }
  if (callToast && bookingSection && "IntersectionObserver" in window) {
    const bookingObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          callToast.classList.toggle("is-hidden-by-footer", entry.isIntersecting);
        });
      },
      { threshold: 0.05 }
    );
    bookingObserver.observe(bookingSection);
  }

  const reviewVideoCards = document.querySelectorAll("[data-review-video]");
  if (reviewVideoCards.length) {
    const withAutoplay = (rawUrl) => {
      if (!rawUrl) return "";
      try {
        const url = new URL(rawUrl);
        url.searchParams.set("autoplay", "1");
        return url.toString();
      } catch (_) {
        if (rawUrl.includes("?")) return `${rawUrl}&autoplay=1`;
        return `${rawUrl}?autoplay=1`;
      }
    };

    reviewVideoCards.forEach((card) => {
      const cover = card.querySelector("[data-review-video-cover]");
      const iframe = card.querySelector("[data-review-video-iframe]");
      if (!cover || !iframe) return;

      const src = iframe.getAttribute("data-src") || iframe.getAttribute("src") || "";
      const activate = () => {
        if (!iframe.getAttribute("src")) {
          iframe.setAttribute("src", withAutoplay(src));
        }
        card.classList.add("is-active");
      };

      cover.addEventListener("click", activate);
    });
  }

  const officeTimeNodes = document.querySelectorAll("[data-office-time]");
  if (officeTimeNodes.length) {
    const formatters = new Map();
    const getFormatter = (timeZone) => {
      if (!formatters.has(timeZone)) {
        formatters.set(
          timeZone,
          new Intl.DateTimeFormat("fr-FR", {
            hour: "2-digit",
            minute: "2-digit",
            hour12: false,
            timeZone
          })
        );
      }
      return formatters.get(timeZone);
    };

    const updateOfficeTimes = () => {
      const now = new Date();
      officeTimeNodes.forEach((node) => {
        const timeZone = node.getAttribute("data-timezone");
        if (!timeZone) return;
        try {
          node.textContent = getFormatter(timeZone).format(now);
        } catch (_) {}
      });
    };

    updateOfficeTimes();
    window.setInterval(updateOfficeTimes, 1000);
  }

  const faqItems = document.querySelectorAll(".faq-item");
  if (faqItems.length) {
    faqItems.forEach((item) => {
      const question = item.querySelector(".faq-question");
      const answer = item.querySelector(".faq-answer");
      const icon = item.querySelector(".icon");
      if (!question || !answer) return;

      question.addEventListener("click", () => {
        const isOpen = item.classList.contains("is-open");

        faqItems.forEach((otherItem) => {
          const otherQuestion = otherItem.querySelector(".faq-question");
          const otherAnswer = otherItem.querySelector(".faq-answer");
          const otherIcon = otherItem.querySelector(".icon");
          if (!otherQuestion || !otherAnswer) return;
          otherItem.classList.remove("is-open");
          otherQuestion.setAttribute("aria-expanded", "false");
          otherAnswer.style.maxHeight = "0px";
          if (otherIcon) otherIcon.textContent = "+";
        });

        if (isOpen) return;

        item.classList.add("is-open");
        question.setAttribute("aria-expanded", "true");
        answer.style.maxHeight = `${answer.scrollHeight}px`;
        if (icon) icon.textContent = "−";
      });
    });
  }

  const faqTabs = document.querySelectorAll(".faq-tab");
  if (faqTabs.length && faqItems.length) {
    const applyFaqFilter = (category) => {
      faqItems.forEach((item) => {
        const matches = item.getAttribute("data-faq-category") === category;
        item.hidden = !matches;
        if (!matches) {
          const question = item.querySelector(".faq-question");
          const answer = item.querySelector(".faq-answer");
          const icon = item.querySelector(".icon");
          item.classList.remove("is-open");
          if (question) question.setAttribute("aria-expanded", "false");
          if (answer) answer.style.maxHeight = "0px";
          if (icon) icon.textContent = "+";
        }
      });
    };

    faqTabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        faqTabs.forEach((otherTab) => {
          otherTab.classList.remove("is-active");
          otherTab.setAttribute("aria-selected", "false");
        });
        tab.classList.add("is-active");
        tab.setAttribute("aria-selected", "true");
        applyFaqFilter(tab.getAttribute("data-faq-category"));
      });
    });

    const initialTab = document.querySelector(".faq-tab.is-active") || faqTabs[0];
    applyFaqFilter(initialTab.getAttribute("data-faq-category"));
  }

  const realisationsCarousel = document.querySelector("[data-realisations-carousel]");
  const standalonePreviewTriggers = Array.from(document.querySelectorAll("[data-preview-trigger]"));

  if (!realisationsCarousel && standalonePreviewTriggers.length) {
    const previewModal = document.querySelector("[data-project-preview-modal]");
    const previewIframe = previewModal ? previewModal.querySelector("[data-project-preview-iframe]") : null;
    const previewAddress = previewModal ? previewModal.querySelector("[data-project-preview-address]") : null;
    const previewCloseButtons = previewModal ? previewModal.querySelectorAll("[data-project-preview-close]") : [];
    let previewCloseTimeoutId = null;
    let previewLoadTimeoutId = null;
    let activePreviewUrl = "";
    let activePreviewDisplayUrl = "";
    let previewLoaded = false;

    const PREVIEW_CLOSE_DURATION = 240;
    const PREVIEW_LOAD_TIMEOUT = 2600;

    if (previewModal) {
      previewModal.hidden = !previewModal.classList.contains("is-open");
      previewModal.inert = !previewModal.classList.contains("is-open");
    }

    const openPreviewInNewTab = (url) => {
      if (!url) return;
      const newWindow = window.open(url, "_blank", "noopener,noreferrer");
      if (newWindow) return;
      window.location.href = url;
    };

    const clearPreviewLoadTimeout = () => {
      if (!previewLoadTimeoutId) return;
      window.clearTimeout(previewLoadTimeoutId);
      previewLoadTimeoutId = null;
    };

    const shouldFallbackToExternal = () => {
      if (!previewIframe) return true;

      try {
        const frameWindow = previewIframe.contentWindow;
        const frameDocument = previewIframe.contentDocument;
        const frameHref = frameWindow && frameWindow.location ? frameWindow.location.href : "";
        const frameText = ((frameDocument && frameDocument.body && frameDocument.body.textContent) || "")
          .replace(/\s+/g, " ")
          .trim()
          .toLowerCase();

        if (!frameHref || frameHref === "about:blank") return true;
        if (
          frameText &&
          /(refused to connect|a refusé la connexion|blocked|x-frame-options|content security policy|can.t be displayed|ne peut pas être affichée)/i.test(frameText)
        ) {
          return true;
        }

        return false;
      } catch (_) {
        return false;
      }
    };

    const closePreview = () => {
      if (!previewModal || !previewIframe) return;
      if (!previewModal.classList.contains("is-open")) return;

      clearPreviewLoadTimeout();
      previewModal.classList.remove("is-open");
      previewModal.classList.add("is-closing");
      previewModal.setAttribute("aria-hidden", "true");
      previewModal.inert = true;
      syncBodyScrollLock();

      if (previewCloseTimeoutId) {
        window.clearTimeout(previewCloseTimeoutId);
      }

      previewCloseTimeoutId = window.setTimeout(() => {
        previewModal.classList.remove("is-closing");
        previewIframe.src = "";
        previewModal.hidden = true;
        activePreviewUrl = "";
        activePreviewDisplayUrl = "";
        previewLoaded = false;
      }, PREVIEW_CLOSE_DURATION);
    };

    const openPreview = (url, displayUrl) => {
      if (!previewModal || !previewIframe || !url) return;

      if (previewCloseTimeoutId) {
        window.clearTimeout(previewCloseTimeoutId);
        previewCloseTimeoutId = null;
      }

      clearPreviewLoadTimeout();
      activePreviewUrl = url;
      activePreviewDisplayUrl = displayUrl || url;
      previewLoaded = false;
      previewModal.hidden = false;
      previewModal.inert = false;
      previewModal.classList.remove("is-closing");
      if (previewAddress) previewAddress.textContent = activePreviewDisplayUrl;
      previewIframe.src = url;
      previewModal.classList.add("is-open");
      previewModal.setAttribute("aria-hidden", "false");
      syncBodyScrollLock();

      previewLoadTimeoutId = window.setTimeout(() => {
        if (previewLoaded || !previewModal.classList.contains("is-open")) return;
        closePreview();
        openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
      }, PREVIEW_LOAD_TIMEOUT);
    };

    if (previewIframe) {
      previewIframe.addEventListener("load", () => {
        previewLoaded = true;
        window.setTimeout(() => {
          if (!activePreviewUrl || !previewModal || !previewModal.classList.contains("is-open")) return;
          if (!shouldFallbackToExternal()) {
            clearPreviewLoadTimeout();
            return;
          }

          clearPreviewLoadTimeout();
          closePreview();
          openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
        }, 180);
      });

      previewIframe.addEventListener("error", () => {
        clearPreviewLoadTimeout();
        if (!activePreviewUrl) return;
        closePreview();
        openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
      });
    }

    standalonePreviewTriggers.forEach((trigger) => {
      trigger.addEventListener("click", (event) => {
        const previewUrl = trigger.getAttribute("data-preview-url");
        const previewDisplayUrl = trigger.getAttribute("data-preview-display-url");
        const previewExternalOnly = trigger.hasAttribute("data-preview-external-only");
        if (!previewUrl) return;
        event.preventDefault();
        if (previewExternalOnly) {
          openPreviewInNewTab(previewDisplayUrl || previewUrl);
          return;
        }
        openPreview(previewUrl, previewDisplayUrl);
      });
    });

    previewCloseButtons.forEach((btn) => {
      btn.addEventListener("click", closePreview);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closePreview();
    });
  }

  if (realisationsCarousel) {
    const realisationSlides = Array.from(realisationsCarousel.querySelectorAll(".realisations-slide"));
    const prevBtn = realisationsCarousel.querySelector("[data-realisations-prev]");
    const nextBtn = realisationsCarousel.querySelector("[data-realisations-next]");
    const previewModal = document.querySelector("[data-project-preview-modal]");
    const previewIframe = previewModal ? previewModal.querySelector("[data-project-preview-iframe]") : null;
    const previewAddress = previewModal ? previewModal.querySelector("[data-project-preview-address]") : null;
    const previewCloseButtons = previewModal ? previewModal.querySelectorAll("[data-project-preview-close]") : [];
    let previewCloseTimeoutId = null;
    let previewLoadTimeoutId = null;
    let activePreviewUrl = "";
    let activePreviewDisplayUrl = "";
    let previewLoaded = false;
    let stopRealisationsAutoplay = () => {};
    let startRealisationsAutoplay = () => {};

    const PREVIEW_CLOSE_DURATION = 240;
    const PREVIEW_LOAD_TIMEOUT = 2600;

    if (previewModal) {
      previewModal.hidden = !previewModal.classList.contains("is-open");
      previewModal.inert = !previewModal.classList.contains("is-open");
    }

    const openPreviewInNewTab = (url) => {
      if (!url) return;
      const newWindow = window.open(url, "_blank", "noopener,noreferrer");
      if (newWindow) return;
      window.location.href = url;
    };

    const clearPreviewLoadTimeout = () => {
      if (!previewLoadTimeoutId) return;
      window.clearTimeout(previewLoadTimeoutId);
      previewLoadTimeoutId = null;
    };

    const shouldFallbackToExternal = () => {
      if (!previewIframe) return true;

      try {
        const frameWindow = previewIframe.contentWindow;
        const frameDocument = previewIframe.contentDocument;
        const frameHref = frameWindow && frameWindow.location ? frameWindow.location.href : "";
        const frameText = ((frameDocument && frameDocument.body && frameDocument.body.textContent) || "")
          .replace(/\s+/g, " ")
          .trim()
          .toLowerCase();

        if (!frameHref || frameHref === "about:blank") return true;
        if (
          frameText &&
          /(refused to connect|a refusé la connexion|blocked|x-frame-options|content security policy|can.t be displayed|ne peut pas être affichée)/i.test(frameText)
        ) {
          return true;
        }

        return false;
      } catch (_) {
        return false;
      }
    };

    const closePreview = () => {
      if (!previewModal) return;
      if (!previewModal.classList.contains("is-open")) return;

      clearPreviewLoadTimeout();
      previewModal.classList.remove("is-open");
      previewModal.classList.add("is-closing");
      previewModal.setAttribute("aria-hidden", "true");
      previewModal.inert = true;
      syncBodyScrollLock();

      if (previewCloseTimeoutId) {
        window.clearTimeout(previewCloseTimeoutId);
      }

      previewCloseTimeoutId = window.setTimeout(() => {
        previewModal.classList.remove("is-closing");
        if (previewIframe) previewIframe.src = "";
        previewModal.hidden = true;
        activePreviewUrl = "";
        activePreviewDisplayUrl = "";
        previewLoaded = false;
      }, PREVIEW_CLOSE_DURATION);

      startRealisationsAutoplay();
    };

    const openPreview = (url, displayUrl) => {
      if (!previewModal || !previewIframe) return;
      stopRealisationsAutoplay();

      if (previewCloseTimeoutId) {
        window.clearTimeout(previewCloseTimeoutId);
        previewCloseTimeoutId = null;
      }

      clearPreviewLoadTimeout();
      activePreviewUrl = url;
      activePreviewDisplayUrl = displayUrl || url;
      previewLoaded = false;
      previewModal.hidden = false;
      previewModal.inert = false;
      previewModal.classList.remove("is-closing");
      if (previewAddress) previewAddress.textContent = activePreviewDisplayUrl;
      previewIframe.src = url;
      previewModal.classList.add("is-open");
      previewModal.setAttribute("aria-hidden", "false");
      syncBodyScrollLock();

      previewLoadTimeoutId = window.setTimeout(() => {
        if (previewLoaded || !previewModal.classList.contains("is-open")) return;
        closePreview();
        openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
      }, PREVIEW_LOAD_TIMEOUT);
    };

    if (previewIframe) {
      previewIframe.addEventListener("load", () => {
        previewLoaded = true;
        window.setTimeout(() => {
          if (!activePreviewUrl || !previewModal || !previewModal.classList.contains("is-open")) return;
          if (!shouldFallbackToExternal()) {
            clearPreviewLoadTimeout();
            return;
          }

          clearPreviewLoadTimeout();
          closePreview();
          openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
        }, 180);
      });

      previewIframe.addEventListener("error", () => {
        clearPreviewLoadTimeout();
        if (!activePreviewUrl) return;
        closePreview();
        openPreviewInNewTab(activePreviewDisplayUrl || activePreviewUrl);
      });
    }

    previewCloseButtons.forEach((btn) => {
      btn.addEventListener("click", closePreview);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closePreview();
    });

    if (realisationSlides.length > 1) {
      let currentIndex = 0;
      const AUTOPLAY_DELAY = 4000;
      let autoplayTimeoutId = null;
      let currentViewportMode = "";

      const getRealisationsViewportMode = () => {
        if (window.matchMedia("(max-width: 620px)").matches) return "mobile";
        if (window.matchMedia("(max-width: 992px)").matches) return "tablet";
        return "desktop";
      };

      const getRealisationsSlideStyles = (state) => {
        const viewportMode = getRealisationsViewportMode();
        const isMobile = viewportMode === "mobile";
        const isTablet = viewportMode === "tablet";

        const transforms = {
          active: "translate(-50%, -50%) scale(1)",
          prev: isMobile
            ? "translate(calc(-50% - 58%), -50%) scale(0.84) rotate(-2deg)"
            : isTablet
              ? "translate(calc(-50% - 54%), -50%) scale(0.82) rotate(-2deg)"
              : "translate(calc(-50% - 46%), -50%) scale(0.84) rotate(-3deg)",
          next: isMobile
            ? "translate(calc(-50% + 58%), -50%) scale(0.84) rotate(2deg)"
            : isTablet
              ? "translate(calc(-50% + 54%), -50%) scale(0.82) rotate(2deg)"
              : "translate(calc(-50% + 46%), -50%) scale(0.84) rotate(3deg)",
          farLeft: isMobile
            ? "translate(calc(-50% - 88%), -50%) scale(0.7)"
            : "translate(calc(-50% - 78%), -50%) scale(0.72)",
          farRight: isMobile
            ? "translate(calc(-50% + 88%), -50%) scale(0.7)"
            : "translate(calc(-50% + 78%), -50%) scale(0.72)"
        };

        const styles = {
          active: { opacity: "1", zIndex: "3", filter: "saturate(1)", pointerEvents: "auto", transform: transforms.active },
          prev: { opacity: "0.44", zIndex: "2", filter: "saturate(0.75)", pointerEvents: "none", transform: transforms.prev },
          next: { opacity: "0.44", zIndex: "2", filter: "saturate(0.75)", pointerEvents: "none", transform: transforms.next },
          farLeft: { opacity: "0", zIndex: "1", filter: "saturate(0.75)", pointerEvents: "none", transform: transforms.farLeft },
          farRight: { opacity: "0", zIndex: "1", filter: "saturate(0.75)", pointerEvents: "none", transform: transforms.farRight }
        };

        return styles[state];
      };

      const updateRealisations = () => {
        const total = realisationSlides.length;
        currentViewportMode = getRealisationsViewportMode();
        realisationSlides.forEach((slide, index) => {
          let diff = index - currentIndex;
          if (diff > total / 2) diff -= total;
          if (diff < -total / 2) diff += total;

          slide.classList.remove("is-prev", "is-active", "is-next", "is-far-left", "is-far-right");

          let state = "farRight";

          if (diff === 0) {
            slide.classList.add("is-active");
            state = "active";
          } else if (diff === -1) {
            slide.classList.add("is-prev");
            state = "prev";
          } else if (diff === 1) {
            slide.classList.add("is-next");
            state = "next";
          } else if (diff < -1) {
            slide.classList.add("is-far-left");
            state = "farLeft";
          } else {
            slide.classList.add("is-far-right");
            state = "farRight";
          }

          const styles = getRealisationsSlideStyles(state);
          slide.style.transform = styles.transform;
          slide.style.opacity = styles.opacity;
          slide.style.zIndex = styles.zIndex;
          slide.style.filter = styles.filter;
          slide.style.pointerEvents = styles.pointerEvents;
        });
      };

      const goNext = () => {
        currentIndex = (currentIndex + 1) % realisationSlides.length;
        updateRealisations();
      };

      const goPrev = () => {
        currentIndex = (currentIndex - 1 + realisationSlides.length) % realisationSlides.length;
        updateRealisations();
      };

      stopRealisationsAutoplay = () => {
        if (!autoplayTimeoutId) return;
        window.clearTimeout(autoplayTimeoutId);
        autoplayTimeoutId = null;
      };

      startRealisationsAutoplay = () => {
        if (autoplayTimeoutId) return;
        if (document.hidden) return;
        if (previewModal && previewModal.classList.contains("is-open")) return;
        autoplayTimeoutId = window.setTimeout(() => {
          autoplayTimeoutId = null;
          goNext();
          startRealisationsAutoplay();
        }, AUTOPLAY_DELAY);
      };

      const restartRealisationsAutoplay = () => {
        stopRealisationsAutoplay();
        startRealisationsAutoplay();
      };

      if (nextBtn) {
        nextBtn.addEventListener("click", (event) => {
          event.preventDefault();
          event.stopPropagation();
          goNext();
          restartRealisationsAutoplay();
        });
      }

      if (prevBtn) {
        prevBtn.addEventListener("click", (event) => {
          event.preventDefault();
          event.stopPropagation();
          goPrev();
          restartRealisationsAutoplay();
        });
      }

      realisationSlides.forEach((slide) => {
        const caseLink = slide.querySelector(".realisations-case-link");
        if (caseLink) {
          caseLink.addEventListener("click", (event) => {
            event.stopPropagation();
          });
        }

        slide.addEventListener("click", () => {
          if (!slide.classList.contains("is-active")) return;
          const previewUrl = slide.getAttribute("data-preview-url");
          const previewDisplayUrl = slide.getAttribute("data-preview-display-url");
          if (!previewUrl) return;
          openPreview(previewUrl, previewDisplayUrl);
        });
      });

      realisationsCarousel.addEventListener("mouseenter", stopRealisationsAutoplay);
      realisationsCarousel.addEventListener("mouseleave", startRealisationsAutoplay);
      realisationsCarousel.addEventListener("focusin", stopRealisationsAutoplay);
      realisationsCarousel.addEventListener("focusout", (event) => {
        if (realisationsCarousel.contains(event.relatedTarget)) return;
        startRealisationsAutoplay();
      });

      document.addEventListener("visibilitychange", () => {
        if (document.hidden) {
          stopRealisationsAutoplay();
          return;
        }
        startRealisationsAutoplay();
      });

      window.addEventListener("resize", () => {
        const nextViewportMode = getRealisationsViewportMode();
        if (nextViewportMode === currentViewportMode) return;
        updateRealisations();
      });

      updateRealisations();
      startRealisationsAutoplay();
    }
  }

  document.querySelectorAll(".video-hero-content").forEach((v) => {
    v.muted = true;

    // Une video marquee data-lazy-video est hydratee plus tard. Lui poser
    // autoplay ici annule son preload="none" : le navigateur telecharge la
    // video pendant le chargement critique, et sa premiere frame devient un
    // candidat LCP tardif. Le lazy-loader s'en charge a l'hydratation, et le
    // poster affiche deja cette premiere frame entre-temps.
    if (v.hasAttribute("data-lazy-video")) return;

    v.setAttribute("autoplay", "");

    const ensureAutoplay = () => {
      if (!v.play) return;
      const playPromise = v.play();
      if (playPromise && typeof playPromise.catch === "function") {
        playPromise.catch(() => {});
      }
    };

    if (v.readyState >= 2) {
      ensureAutoplay();
      return;
    }

    v.addEventListener("loadeddata", ensureAutoplay, { once: true });
  });

  const players = document.querySelectorAll(".video-hero-player");
  if (!players.length) return;

  players.forEach((player) => {
    const controls = player.querySelector(".video-hero-controls");
    const video = player.querySelector(".video-hero-content");
    const playBtn = player.querySelector('[data-action="toggle-play"]');
    const soundBtn = player.querySelector('[data-action="toggle-sound"]');
    const seekInput = player.querySelector('[data-action="seek"]');

    if (!video || !playBtn || !soundBtn || !seekInput || !controls) return;

    const playIcon = playBtn.querySelector("i");
    const soundIcon = soundBtn.querySelector("i");
    const fullscreenBtn = document.createElement("button");
    fullscreenBtn.type = "button";
    fullscreenBtn.className = "video-control-btn";
    fullscreenBtn.setAttribute("aria-label", "Passer en plein ecran");
    fullscreenBtn.innerHTML = '<i class="fa-solid fa-expand"></i>';
    controls.appendChild(fullscreenBtn);
    const fullscreenIcon = fullscreenBtn.querySelector("i");
    const unmuteHint = document.createElement("button");
    unmuteHint.type = "button";
    unmuteHint.className = "video-unmute-hint";
    unmuteHint.innerHTML = '<i class="fa-solid fa-volume-xmark"></i><span>' + T_SOUND_ON + '</span>';
    unmuteHint.setAttribute("aria-label", T_SOUND_ON);
    player.appendChild(unmuteHint);

    const syncPlayState = () => {
      const paused = video.paused;
      if (playIcon) {
        playIcon.classList.toggle("fa-play", paused);
        playIcon.classList.toggle("fa-pause", !paused);
      }
      playBtn.setAttribute("aria-label", paused ? "Lire la video" : "Mettre en pause");
    };

    const syncSoundState = () => {
      const muted = video.muted;
      if (soundIcon) {
        soundIcon.classList.toggle("fa-volume-xmark", muted);
        soundIcon.classList.toggle("fa-volume-high", !muted);
      }
      soundBtn.setAttribute("aria-label", muted ? T_SOUND_ON : T_SOUND_OFF);
      unmuteHint.classList.toggle("is-hidden", !muted);
    };

    const syncProgress = () => {
      if (!video.duration || Number.isNaN(video.duration)) return;
      const percent = (video.currentTime / video.duration) * 100;
      seekInput.value = String(percent);
      seekInput.style.setProperty("--progress", `${percent}%`);
    };

    const isFullscreenActive = () => {
      return document.fullscreenElement === player || document.webkitFullscreenElement === player;
    };

    const syncFullscreenState = () => {
      const active = isFullscreenActive();
      if (fullscreenIcon) {
        fullscreenIcon.classList.toggle("fa-expand", !active);
        fullscreenIcon.classList.toggle("fa-compress", active);
      }
      fullscreenBtn.setAttribute("aria-label", active ? "Quitter le plein ecran" : "Passer en plein ecran");
    };

    playBtn.addEventListener("click", async () => {
      if (video.paused) {
        try {
          await video.play();
        } catch (_) {
          return;
        }
      } else {
        video.pause();
      }
      syncPlayState();
    });

    video.addEventListener("click", async () => {
      if (video.paused) {
        try {
          await video.play();
        } catch (_) {
          return;
        }
      } else {
        video.pause();
      }
      syncPlayState();
    });

    soundBtn.addEventListener("click", () => {
      video.muted = !video.muted;
      syncSoundState();
    });

    unmuteHint.addEventListener("click", () => {
      video.muted = false;
      syncSoundState();
    });

    fullscreenBtn.addEventListener("click", async () => {
      if (isFullscreenActive()) {
        if (document.exitFullscreen) {
          await document.exitFullscreen();
        } else if (document.webkitExitFullscreen) {
          document.webkitExitFullscreen();
        }
        syncFullscreenState();
        return;
      }

      if (player.requestFullscreen) {
        await player.requestFullscreen();
      } else if (player.webkitRequestFullscreen) {
        player.webkitRequestFullscreen();
      } else if (video.webkitEnterFullscreen) {
        video.webkitEnterFullscreen();
      }
      syncFullscreenState();
    });

    seekInput.addEventListener("input", () => {
      if (!video.duration || Number.isNaN(video.duration)) return;
      const percent = Number(seekInput.value);
      seekInput.style.setProperty("--progress", `${percent}%`);
      const target = (percent / 100) * video.duration;
      video.currentTime = target;
    });

    video.addEventListener("play", syncPlayState);
    video.addEventListener("pause", syncPlayState);
    video.addEventListener("timeupdate", syncProgress);
    video.addEventListener("loadedmetadata", syncProgress);
    video.addEventListener("volumechange", syncSoundState);
    document.addEventListener("fullscreenchange", syncFullscreenState);
    document.addEventListener("webkitfullscreenchange", syncFullscreenState);

    syncPlayState();
    syncSoundState();
    syncFullscreenState();
    seekInput.style.setProperty("--progress", "0%");
    syncProgress();
  });
});




// Les avis et le manifeste ne sont utiles que près de leur section.
(function () {
  // On observe la section entière : #track-left est vide (0 × 0 px) tant que
  // les avis ne sont pas chargés, l'observer ne le verrait jamais apparaître.
  const targets = [...document.querySelectorAll('#track-left, .scroll-manifesto')]
    .map(el => el.closest('section') || el);
  if (!targets.length) return;
  const base = new URL('.', document.currentScript.src);
  let loaded = false;
  const load = () => {
    if (loaded) return;
    loaded = true;
    const script = document.createElement('script');
    script.src = new URL('marketing.min.js', base).href;
    script.async = true;
    document.head.appendChild(script);
  };
  if (!('IntersectionObserver' in window)) { load(); return; }
  const observer = new IntersectionObserver(entries => {
    if (entries.some(entry => entry.isIntersecting)) { observer.disconnect(); load(); }
  }, { rootMargin: '500px' });
  targets.forEach(target => observer.observe(target));
})();

// Année dynamique.
// .copyright-year : l'année courante (footer).
// [data-year] : l'année courante, décalée de la valeur de l'attribut si elle est
// fournie (data-year="1" -> année prochaine). Réservé aux mentions réellement
// perpétuelles — jamais un titre d'article, dont le contenu, lui, ne se met pas
// à jour tout seul.
(function () {
  var now = new Date().getFullYear();
  document.querySelectorAll(".copyright-year").forEach(function (el) {
    el.textContent = now;
  });
  document.querySelectorAll("[data-year]").forEach(function (el) {
    var offset = parseInt(el.getAttribute("data-year"), 10);
    el.textContent = now + (isNaN(offset) ? 0 : offset);
  });
})();

// Generic horizontal carousel used by blog and realisations pages.
(function () {
  var carousels = Array.from(document.querySelectorAll("[data-blog-carousel]"));
  if (!carousels.length) return;

  carousels.forEach(function (root) {
    if (root.dataset.carouselReady === "true") return;
    var track = root.querySelector("[data-blog-carousel-track]");
    var slides = Array.from(root.querySelectorAll(".blog-hero-carousel__slide"));
    var dots = Array.from(root.querySelectorAll("[data-blog-carousel-dot]"));
    var prev = root.querySelector("[data-blog-carousel-prev]");
    var next = root.querySelector("[data-blog-carousel-next]");
    if (!track || slides.length < 2) return;

    root.dataset.carouselReady = "true";
    var current = 0;
    var autoplayId = null;
    var AUTOPLAY_DELAY = 4200;

    function goTo(index) {
      current = (index + slides.length) % slides.length;
      track.style.transform = "translateX(-" + current * 100 + "%)";
      dots.forEach(function (dot, dotIndex) {
        dot.classList.toggle("is-active", dotIndex === current);
      });
    }

    function stopAutoplay() {
      if (!autoplayId) return;
      window.clearInterval(autoplayId);
      autoplayId = null;
    }

    function startAutoplay() {
      if (autoplayId || document.hidden) return;
      autoplayId = window.setInterval(function () {
        goTo(current + 1);
      }, AUTOPLAY_DELAY);
    }

    function restartAutoplay() {
      stopAutoplay();
      startAutoplay();
    }

    if (prev) {
      prev.addEventListener("click", function (event) {
        event.preventDefault();
        goTo(current - 1);
        restartAutoplay();
      });
    }

    if (next) {
      next.addEventListener("click", function (event) {
        event.preventDefault();
        goTo(current + 1);
        restartAutoplay();
      });
    }

    dots.forEach(function (dot, index) {
      dot.addEventListener("click", function () {
        goTo(index);
        restartAutoplay();
      });
    });

    root.addEventListener("mouseenter", stopAutoplay);
    root.addEventListener("mouseleave", startAutoplay);
    root.addEventListener("focusin", stopAutoplay);
    root.addEventListener("focusout", function (event) {
      if (root.contains(event.relatedTarget)) return;
      startAutoplay();
    });

    document.addEventListener("visibilitychange", function () {
      if (document.hidden) stopAutoplay();
      else startAutoplay();
    });

    goTo(0);
    startAutoplay();
  });
})();

// Bouton Cal.com flottant — modal iframe téléphone
(function() {
  if (window.innerWidth <= 768) return;
  var CAL_POPUP_DISMISSED_KEY = "msd_cal_popup_dismissed";
  function hasDismissedCalPopup() {
    try {
      return window.localStorage.getItem(CAL_POPUP_DISMISSED_KEY) === "1";
    } catch (e) {
      return false;
    }
  }
  function dismissCalPopup() {
    try {
      window.localStorage.setItem(CAL_POPUP_DISMISSED_KEY, "1");
    } catch (e) {}
  }

  if (hasDismissedCalPopup()) return;

  var path = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
  var blockedPrefixes = [
    "/404",
    "/blog",
    "/etudes-de-cas",
    "/recrutement",
    "/affiliation",
    "/configurateur",
    "/confirmation",
    "/confirmation-reservation-appel",
    "/reserver-un-appel",
    "/en/book-a-call"
  ];
  var shouldRenderCalPopup = !blockedPrefixes.some(function(prefix) {
    return path === prefix || path.indexOf(prefix + "/") === 0;
  });

  if (!shouldRenderCalPopup) {
    return;
  }

  var CAL_URL = "https://cal.com/maxens-soldan-msd-media/30min?embed=true&embedType=inline&layout=month_view&theme=dark";
  // Libellés en anglais sur les pages /en/
  var isEn = document.documentElement.lang === "en";
  var CAL_TXT = isEn
    ? { dialog: "Book a call", close: "Close", button: "Book a call" }
    : { dialog: "Prendre rendez-vous", close: "Fermer", button: "Planifiez un appel" };

  // Overlay + modal
  var overlay = document.createElement("div");
  overlay.className = "cal-modal-overlay";
  overlay.hidden = true;
  overlay.innerHTML =
    '<div class="cal-modal" role="dialog" aria-modal="true" aria-label="' + CAL_TXT.dialog + '">' +
      '<button class="cal-modal__close" aria-label="' + CAL_TXT.close + '">&#x2715;</button>' +
      '<iframe id="cal-iframe" src="' + CAL_URL + '" title="' + CAL_TXT.dialog + '" loading="lazy"></iframe>' +
    '</div>';
  document.body.appendChild(overlay);

  // Bouton flottant
  var btn = document.createElement("button");
  btn.className = "cal-float-btn";
  btn.type = "button";
  btn.setAttribute("aria-label", CAL_TXT.button);
  btn.innerHTML =
    '<span class="cal-float-btn__label">' + CAL_TXT.button + '</span>' +
    '<span class="cal-float-btn__notif" aria-hidden="true">1</span>';
  document.body.appendChild(btn);

  function openModal() {
    overlay.hidden = false;
    overlay.classList.add("cal-modal-overlay--open");
  }

  function closeModal() {
    dismissCalPopup();
    overlay.classList.remove("cal-modal-overlay--open");
    overlay.hidden = true;
    btn.classList.remove("cal-float-btn--visible");
    btn.hidden = true;
  }

  btn.addEventListener("click", openModal);
  overlay.querySelector(".cal-modal__close").addEventListener("click", closeModal);
  overlay.addEventListener("click", function(e) {
    if (e.target === overlay) closeModal();
  });
  document.addEventListener("keydown", function(e) {
    if (e.key === "Escape") closeModal();
  });

  btn.classList.add("cal-float-btn--visible");

})();

// Lazy-load des vidéos data-lazy-video : la source ne se charge qu'à l'approche
// du viewport (économise ~3 Mo au chargement initial sur les pages avec vidéo).
(function () {
  var vids = document.querySelectorAll("video[data-lazy-video]");
  if (!vids.length) return;
  function hydrate(v) {
    v.querySelectorAll("source[data-src]").forEach(function (s) {
      s.src = s.getAttribute("data-src");
      s.removeAttribute("data-src");
    });
    v.setAttribute("autoplay", "");
    v.load();
    v.play().catch(function () {});
  }
  // Hydratation seulement après l'événement load : le poster (léger) se peint
  // tôt et reste le candidat LCP, la vidéo ne monopolise pas la bande passante
  // pendant le chargement critique de la page.
  function observeAll() {
    if (!("IntersectionObserver" in window)) {
      vids.forEach(hydrate);
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          io.unobserve(e.target);
          hydrate(e.target);
        }
      });
    }, { rootMargin: "400px" });
    vids.forEach(function (v) { io.observe(v); });
  }
  // Déclenchement à la première interaction (le poster est la première frame,
  // la transition est invisible) avec repli à 15s pour les visiteurs immobiles.
  var armed = false;
  function arm() {
    if (armed) return;
    armed = true;
    observeAll();
    ["pointerdown", "scroll", "mousemove", "touchstart", "keydown"].forEach(function (evt) {
      window.removeEventListener(evt, arm);
    });
  }
  ["pointerdown", "scroll", "mousemove", "touchstart", "keydown"].forEach(function (evt) {
    window.addEventListener(evt, arm, { passive: true, once: true });
  });
  window.setTimeout(arm, 15000);
})();

// Nav mega-menu: position the full-width dropdown right below the navbar
// (recomputed on open since navbar height varies with the announcement banner),
// and keep it open on a short delay so moving the mouse down into the menu
// (across the gap created by its fixed positioning) doesn't close it early.
(function () {
  var navbar = document.querySelector(".navbar");
  if (!navbar) return;
  document.querySelectorAll(".nav-dropdown-item").forEach(function (item) {
    var menu = item.querySelector(".nav-megamenu");
    if (!menu) return;
    var closeTimer;
    var open = function () {
      clearTimeout(closeTimer);
      menu.style.top = navbar.getBoundingClientRect().bottom + "px";
      item.classList.add("is-open");
    };
    var scheduleClose = function () {
      clearTimeout(closeTimer);
      closeTimer = setTimeout(function () {
        item.classList.remove("is-open");
      }, 250);
    };
    item.addEventListener("mouseenter", open);
    item.addEventListener("mouseleave", scheduleClose);
    menu.addEventListener("mouseenter", open);
    menu.addEventListener("mouseleave", scheduleClose);
  });
})();

// Blog article: auto-build the table of contents from the article's own h2s,
// and populate the share buttons with the current page URL.
(function () {
  var toc = document.getElementById("blog-toc");
  var content = document.querySelector(".blog-article-content");
  if (toc && content) {
    var headings = Array.from(content.querySelectorAll("h2[id]"));
    if (headings.length) {
      var list = document.createElement("ul");
      headings.forEach(function (h) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = "#" + h.id;
        a.textContent = h.textContent;
        li.appendChild(a);
        list.appendChild(li);
      });
      var title = document.createElement("h2");
      var isEn = (document.documentElement.lang || "").toLowerCase().indexOf("en") === 0;
      var isCase = document.body.classList.contains("case-study-page");
      title.textContent = isEn
        ? (isCase ? "In this case study:" : "In this article:")
        : (isCase ? "Dans cette étude de cas :" : "Dans cet article :");
      toc.appendChild(title);
      toc.appendChild(list);

      // Section en cours de lecture, surlignée dans le sommaire.
      if ("IntersectionObserver" in window) {
        var links = {};
        list.querySelectorAll("a").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
        var setActive = function (id) {
          Object.keys(links).forEach(function (k) { links[k].classList.toggle("is-active", k === id); });
        };
        var spy = new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) setActive(entry.target.id);
          });
        }, { rootMargin: "0px 0px -70% 0px" });
        headings.forEach(function (h) { spy.observe(h); });
      }
    } else {
      toc.remove();
    }
  }

  // Articles du blog : barre de progression de lecture.
  if (content && document.body.classList.contains("blog-article-page")) {
    var bar = document.createElement("div");
    bar.className = "blog-progress";
    bar.setAttribute("aria-hidden", "true");
    bar.innerHTML = "<span></span>";
    document.body.appendChild(bar);
    var fill = bar.firstChild;
    var ticking = false;
    var update = function () {
      ticking = false;
      var r = content.getBoundingClientRect();
      var total = r.height - window.innerHeight * 0.6;
      var done = Math.min(1, Math.max(0, (-r.top + window.innerHeight * 0.2) / (total > 0 ? total : 1)));
      fill.style.transform = "scaleX(" + done + ")";
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  var shareLinks = document.querySelectorAll("[data-share]");
  if (shareLinks.length) {
    var url = encodeURIComponent(location.href);
    var title = encodeURIComponent(document.title);
    var targets = {
      linkedin: "https://www.linkedin.com/sharing/share-offsite/?url=" + url,
      x: "https://twitter.com/intent/tweet?url=" + url + "&text=" + title,
      facebook: "https://www.facebook.com/sharer/sharer.php?u=" + url
    };
    shareLinks.forEach(function (link) {
      var network = link.getAttribute("data-share");
      if (targets[network]) link.href = targets[network];
    });
  }
})();


// Cote a cote : on synchronise le defilement des deux colonnes en proportion,
// les deux pages n'ayant ni la meme hauteur ni la meme structure. Le verrou
// evite que la colonne pilotee ne renvoie l'evenement a celle qui pilote.
(function () {
  var blocks = document.querySelectorAll("[data-ba-side]");
  if (!blocks.length) return;

  blocks.forEach(function (block) {
    var frames = block.querySelectorAll(".ba-side__frame");
    if (frames.length !== 2) return;
    var locked = false;

    frames.forEach(function (frame, index) {
      frame.addEventListener("scroll", function () {
        if (locked) return;
        locked = true;
        var other = frames[index === 0 ? 1 : 0];
        var travel = frame.scrollHeight - frame.clientHeight;
        var ratio = travel > 0 ? frame.scrollTop / travel : 0;
        other.scrollTop = ratio * (other.scrollHeight - other.clientHeight);
        requestAnimationFrame(function () { locked = false; });
      }, { passive: true });
    });
  });
})();

// ---------- Footer : heure locale des bureaux ----------
(function () {
  // Footer : heure locale de chaque bureau, mise à jour toutes les 30 secondes.
  var clocks = Array.prototype.slice.call(document.querySelectorAll("[data-office-tz]"));
  if (clocks.length) {
    var tick = function () {
      clocks.forEach(function (el) {
        try {
          el.textContent = new Intl.DateTimeFormat("fr-FR", { hour: "2-digit", minute: "2-digit", timeZone: el.getAttribute("data-office-tz") }).format(new Date());
        } catch (e) {}
      });
    };
    tick();
    setInterval(tick, 30000);
  }
})();


// Bandeaux de logos : même vitesse de défilement (en pixels par seconde) que le carrousel des avis.
(function () {
  var sync = function () {
    var avis = document.querySelector(".avis-track");
    var speed = avis && avis.scrollWidth ? avis.scrollWidth / 2 / 60 : 45;
    document.querySelectorAll(".client-logos__track").forEach(function (track) {
      var half = track.scrollWidth / 2;
      if (half > 0 && speed > 0) track.style.animationDuration = (half / speed).toFixed(1) + "s";
    });
  };
  if (document.readyState === "complete") sync();
  else window.addEventListener("load", sync);
  var t;
  window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(sync, 200); });
})();


// WhatsApp : message pré-rempli selon la page (métier, réalisation, tarifs), pour que le visiteur n'ait
// pas à chercher quoi écrire. Le HTML garde le lien nu (header et footer identiques partout) ; un lien
// peut préciser son contexte avec data-wa="tarifs" | "projet" | "accueil".
(function () {
  var NUM = "https://wa.me/33783141287";
  var path = window.location.pathname;
  var en = /^\/en(\/|$)/.test(path) || document.documentElement.lang === "en";
  var hi = en ? "Hi Maxens, " : "Bonjour Maxens, ";
  var PROJETS = {
    "agence-3xl": "Agence 3XL", "aristoi-academia": "Aristoi Academia", "carroz-sports": "Carroz Sports",
    "em-motors": "EM Motors", "hairtattoo": "HairTattoo", "laurence-daien-maestripieri": "Laurence Daien-Maestripieri",
    "marie-troccaz": "Marie Troccaz", "maxime-sciare": "Maxime Sciare", "merz-radiesse": "Radiesse",
    "merz-ultherapy-prime": "Ultherapy Prime", "nation-startup": "Nation Startup"
  };
  var METIERS = {
    "medecin": "je suis médecin et je voudrais un site pour mon cabinet.",
    "dentiste": "je suis dentiste et je voudrais un site pour mon cabinet.",
    "psychologue": "je suis psychologue et je voudrais un site pour mon cabinet.",
    "dermatologue": "je suis dermatologue et je voudrais un site pour mon cabinet.",
    "medecine-esthetique": "j'exerce en médecine esthétique et je voudrais un site pour mon cabinet.",
    "chirurgie-esthetique": "je suis chirurgien esthétique et je voudrais un site.",
    "centre-laser": "j'ai un centre laser et je voudrais un site.",
    "coach": "je suis coach et je voudrais une page pour remplir mon agenda.",
    "avocat": "je suis avocat et je voudrais un site pour mon cabinet.",
    "architecte": "je suis architecte et je voudrais un site pour présenter mes projets.",
    "artisan": "je suis artisan et je voudrais un site pour recevoir plus de demandes.",
    "immobilier": "je travaille dans l'immobilier et je voudrais un site.",
    "restaurant": "j'ai un restaurant et je voudrais un site."
  };
  var slug = function (re) { var m = path.match(re); return m ? m[1] : ""; };
  var message = function (ctx) {
    var projet = PROJETS[slug(/\/(?:realisations|work)\/([^\/]+)/)];
    if (ctx === "projet" || (!ctx && projet)) {
      if (projet) return hi + (en ? "I saw your " + projet + " project and I have a similar one." : "j'ai vu votre projet " + projet + " et j'ai un projet similaire.");
    }
    if (ctx === "tarifs" || /^\/(tarifs|en\/pricing)\//.test(path)) {
      return hi + (en ? "I'm not sure which plan to choose. Here is my website: " : "je ne sais pas quelle formule choisir. Voici l'adresse de mon site : ");
    }
    if (!en) {
      var metier = METIERS[slug(/^\/site-web-([^\/]+)\//)];
      if (metier) return hi + metier;
    }
    if (/landing-page/.test(path)) return hi + (en ? "I'd like a landing page." : "je voudrais une landing page.");
    return hi + (en ? "I'd like a website for my business." : "je voudrais un site pour mon activité.");
  };
  var apply = function () {
    document.querySelectorAll('a[href^="' + NUM + '"]').forEach(function (a) {
      if (a.getAttribute("href").indexOf("?") !== -1) return;
      a.setAttribute("href", NUM + "?text=" + encodeURIComponent(message(a.getAttribute("data-wa"))));
    });
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", apply);
  else apply();
})();
