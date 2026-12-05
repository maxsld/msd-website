/* Page /reserver-un-appel/ (et /en/book-a-call/) : réservation en deux étapes.
   1. Le visiteur choisit son objectif (et donne son site, facultatif).
   2. Il voit les prochains créneaux libres, lus en direct sur l'API publique de Cal.com, et en choisit un.
   Cal.com s'ouvre alors en fenêtre par-dessus la page, directement sur le formulaire de ce créneau,
   avec l'objectif et le site déjà remplis. La fenêtre reste sur notre page : le suivi existant
   (booking_completed par message de l'iframe Cal.com, dans script.js) continue de fonctionner.
   Les valeurs de data-val doivent rester identiques aux options du formulaire Cal.com. */
(function () {
  var card = document.querySelector("[data-booking-picker]");
  if (!card) return;

  var USER = "maxens-soldan-msd-media", EVENT = "30min", CAL_LINK = USER + "/" + EVENT;
  var CAL_URL = "https://cal.com/" + CAL_LINK;
  var FIELD_GOAL = "Quel-est-votre-objectif-principal-avec-ce-projet--";
  var en = document.documentElement.lang === "en";
  var T = en
    ? { slots: "slots", pick: "Choose a time", book: "Book ", at: " at ", empty: "No free slot in the next two weeks.", error: "Available times could not load.", full: "See the full calendar" }
    : { slots: "créneaux", pick: "Choisissez un horaire", book: "Réserver ", at: " à ", empty: "Aucun créneau libre dans les deux prochaines semaines.", error: "Les créneaux n'ont pas pu se charger.", full: "Voir le calendrier complet" };
  var loc = en ? "en-GB" : "fr-FR";
  var tz = "Europe/Paris";
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || tz; } catch (e) {}
  var fmtDay = new Intl.DateTimeFormat(loc, { weekday: "short", timeZone: tz });
  var fmtNum = new Intl.DateTimeFormat(loc, { day: "numeric", month: "short", timeZone: tz });
  var fmtLong = new Intl.DateTimeFormat(loc, { weekday: "long", day: "numeric", month: "long", timeZone: tz });
  var fmtTime = new Intl.DateTimeFormat(loc, { hour: "2-digit", minute: "2-digit", timeZone: tz });
  var time = function (d) { var t = fmtTime.format(d); return en ? t : t.replace(":", " h "); };
  var clean = function (s) { return s.replace(".", ""); };

  var step1 = card.querySelector('[data-step="1"]'), step2 = card.querySelector('[data-step="2"]');
  var dots = card.querySelectorAll("[data-dot]");
  var daysEl = card.querySelector("[data-days]"), timesEl = card.querySelector("[data-times]");
  var bookBtn = card.querySelector("[data-book]"), statusEl = card.querySelector("[data-status]");
  var siteInput = card.querySelector("[data-site]");
  var goal = null, chosen = null, prefill = {};
  var aff = new URLSearchParams(location.search).get("aff");
  var track = function (name, data) { if (typeof window.msdTrack === "function") window.msdTrack(name, data || {}); };

  /* ---------- Cal.com (fenêtre), chargé au passage à l'étape 2 ---------- */
  var calReady = false, calFailed = false;
  function loadCal() {
    if (calReady) return;
    calReady = true;
    (function (C, A, L) { var p = function (a, ar) { a.q.push(ar); }; var d = C.document; C.Cal = C.Cal || function () { var cal = C.Cal; var ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; var s = d.createElement("script"); s.src = A; s.onerror = function () { calFailed = true; }; d.head.appendChild(s); cal.loaded = true; } if (ar[0] === L) { var api = function () { p(api, arguments); }; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
    window.Cal("init", "visio", { origin: "https://cal.com" });
    window.Cal.ns.visio("ui", { theme: "light", cssVarsPerTheme: { light: { "cal-brand": "#2f6bff" } } });
  }
  function openCal(extra) {
    var config = { theme: "light" }, k;
    for (k in prefill) config[k] = prefill[k];
    for (k in extra || {}) config[k] = extra[k];
    if (aff) config["metadata[ref]"] = aff;
    if (calFailed || !window.Cal || !window.Cal.ns || !window.Cal.ns.visio) {
      location.href = CAL_URL + "?" + new URLSearchParams(config).toString();
      return;
    }
    window.Cal.ns.visio("modal", { calLink: CAL_LINK, config: config });
  }

  /* ---------- Étape 1 : objectif et site ---------- */
  card.querySelectorAll("[data-goal]").forEach(function (b) {
    b.addEventListener("click", function () {
      card.querySelectorAll("[data-goal]").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
      b.setAttribute("aria-pressed", "true");
      goal = b.getAttribute("data-val");
    });
  });
  function go(n) {
    step1.hidden = n !== 1;
    step2.hidden = n !== 2;
    dots[0].className = n === 1 ? "is-on" : "is-done";
    dots[1].className = n === 2 ? "is-on" : "";
    dots[0].querySelector("b").textContent = n === 2 ? "✓" : "1";
  }
  card.querySelector("[data-next]").addEventListener("click", function () {
    var site = siteInput.value.trim();
    prefill = {};
    if (goal) prefill[FIELD_GOAL] = goal;
    if (site) { prefill.website = "Oui"; prefill.title = site; }
    loadCal();
    go(2);
    track("booking_step", { step: "slots", goal: goal || "(none)", has_site: site ? "yes" : "no" });
    var top = card.getBoundingClientRect().top;
    if (top < 0) card.scrollIntoView({ behavior: "smooth", block: "start" });
  });
  card.querySelector("[data-prev]").addEventListener("click", function () { go(1); });
  card.querySelectorAll("[data-full]").forEach(function (a) {
    // Le snippet Cal.com met les appels en file tant que embed.js charge : pas besoin d'attendre.
    a.addEventListener("click", function (e) { e.preventDefault(); loadCal(); openCal(); track("booking_intent", { provider: "cal", cta_location: "booking_picker_full_calendar" }); });
  });

  /* ---------- Étape 2 : créneaux ---------- */
  function setBook() {
    if (!chosen) { bookBtn.disabled = true; bookBtn.textContent = T.pick; return; }
    var d = new Date(chosen);
    bookBtn.disabled = false;
    bookBtn.textContent = T.book + fmtLong.format(d) + T.at + time(d) + " →";
  }
  function pickDay(data, day) {
    daysEl.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-selected", String(b.getAttribute("data-day") === day)); });
    timesEl.textContent = "";
    chosen = null;
    setBook();
    data[day].forEach(function (s) {
      var t = document.createElement("button");
      t.type = "button";
      t.className = "slot-time";
      t.setAttribute("aria-pressed", "false");
      t.textContent = time(new Date(s.start));
      t.addEventListener("click", function () {
        timesEl.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        t.setAttribute("aria-pressed", "true");
        chosen = s.start;
        setBook();
      });
      timesEl.appendChild(t);
    });
  }
  function render(data) {
    var days = Object.keys(data || {}).filter(function (d) { return data[d] && data[d].length; }).sort().slice(0, 5);
    if (!days.length) { showStatus(T.empty); return; }
    daysEl.textContent = "";
    days.forEach(function (day) {
      var dt = new Date(data[day][0].start);
      var b = document.createElement("button");
      b.type = "button";
      b.className = "slot-day";
      b.setAttribute("role", "tab");
      b.setAttribute("data-day", day);
      b.innerHTML = "<span></span><b></b><small></small>";
      b.children[0].textContent = clean(fmtDay.format(dt));
      b.children[1].textContent = clean(fmtNum.format(dt));
      b.children[2].textContent = data[day].length + " " + T.slots;
      b.addEventListener("click", function () { pickDay(data, day); });
      daysEl.appendChild(b);
    });
    pickDay(data, days[0]);
  }
  function showStatus(msg) {
    card.querySelectorAll("[data-slots-ui]").forEach(function (el) { el.hidden = true; });
    statusEl.hidden = false;
    statusEl.querySelector("p").textContent = msg;
  }
  bookBtn.addEventListener("click", function () {
    if (!chosen) return;
    var day = chosen.slice(0, 10);
    track("booking_intent", { provider: "cal", cta_location: "booking_picker", cta_text: bookBtn.textContent, goal: goal || "(none)" });
    openCal({ date: day, month: day.slice(0, 7), slot: new Date(chosen).toISOString() });
  });

  function ymd(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  var now = new Date(), end = new Date(now.getTime() + 14 * 864e5);
  var api = "https://api.cal.com/v2/slots?eventTypeSlug=" + EVENT + "&username=" + USER + "&start=" + ymd(now) + "&end=" + ymd(end) + "&timeZone=" + encodeURIComponent(tz);
  fetch(api, { headers: { "cal-api-version": "2024-09-04" } })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (j) { render(j && j.data); })
    .catch(function () { showStatus(T.error); });
})();
