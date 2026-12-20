// Header commun à tout le site (refonte 2026) : méga-menus et sélecteur de langue.
// Le menu plein écran des pages (mobile), l'adresse e-mail, les horloges et l'année du footer
// sont gérés par assets/js/script.js.
(function () {
  var nav = document.getElementById('nav');
  if (!nav) return;

  // Méga-menus : positionnés juste sous la navbar, fermeture différée
  // pour laisser le temps de descendre la souris dans le menu
  document.querySelectorAll('.nav-dropdown-item').forEach(function (item) {
    var menu = item.querySelector('.nav-megamenu');
    var closeTimer;
    var open = function () {
      clearTimeout(closeTimer);
      menu.style.top = nav.getBoundingClientRect().bottom + 'px';
      item.classList.add('is-open');
    };
    var scheduleClose = function () {
      clearTimeout(closeTimer);
      closeTimer = setTimeout(function () { item.classList.remove('is-open'); }, 250);
    };
    item.addEventListener('mouseenter', open);
    item.addEventListener('mouseleave', scheduleClose);
    menu.addEventListener('mouseenter', open);
    menu.addEventListener('mouseleave', scheduleClose);
  });

  // Langue : la version anglaise vit sur /en/
  var langSwitch = document.querySelector('[data-lang-switch]');
  var langBtn = langSwitch.querySelector('button');
  var langMenu = langSwitch.querySelector('ul');
  function setLangMenu(open) {
    langMenu.hidden = !open;
    langBtn.setAttribute('aria-expanded', String(open));
  }
  langBtn.addEventListener('click', function () { setLangMenu(langMenu.hidden); });
  document.addEventListener('click', function (e) { if (!langSwitch.contains(e.target)) setLangMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setLangMenu(false); });
})();

// Revue UI/UX du 2026-12-20 (U2, U4) : en-tête qui revient quand on remonte (ordinateur),
// réservation, WhatsApp et langue dans le menu mobile, barre « Réserver une visio » en bas d'écran (mobile).
(function () {
  var nav = document.getElementById('nav');
  if (!nav) return;
  var en = document.documentElement.lang === 'en';
  var bookUrl = 'https://msd-media.com/' + (en ? 'en/book-a-call/' : 'reserver-un-appel/');
  var onBooking = /\/(reserver-un-appel|en\/book-a-call)\//.test(location.pathname);

  // Menu mobile : action principale, WhatsApp et langues en bas du menu
  var dd = nav.querySelector('[data-nav-menu-dropdown]');
  if (dd && !dd.querySelector('.nav-menu-dropdown__extra')) {
    var extra = document.createElement('div');
    extra.className = 'nav-menu-dropdown__extra';
    var book = nav.querySelector('.nav__right .contact-button');
    if (book) extra.appendChild(book.cloneNode(true));
    var wa = nav.querySelector('.nav__right .whatsapp-nav-button');
    if (wa) extra.appendChild(wa.cloneNode(true));
    nav.querySelectorAll('.lang-switch__menu a').forEach(function (a) {
      var l = document.createElement('a');
      l.className = 'nav-menu-dropdown__lang';
      l.href = a.getAttribute('href');
      l.textContent = (a.getAttribute('data-lang') || '').toUpperCase();
      if (a.getAttribute('aria-current')) l.setAttribute('aria-current', 'true');
      if (a.getAttribute('hreflang')) { l.hreflang = a.getAttribute('hreflang'); l.lang = a.getAttribute('hreflang'); }
      extra.appendChild(l);
    });
    dd.appendChild(extra);
  }

  // Ordinateur : l'en-tête se cache en descendant et revient dès qu'on remonte
  var desktop = window.matchMedia('(min-width: 1025px)');
  var lastY = window.scrollY;
  function headerOnScroll() {
    var y = window.scrollY;
    nav.classList.toggle('is-stuck', y > 4);
    if (!desktop.matches || y < 300 || nav.querySelector('.nav-dropdown-item.is-open, .lang-switch__menu:not([hidden])')) {
      nav.classList.remove('is-hidden');
    } else if (Math.abs(y - lastY) > 6) {
      nav.classList.toggle('is-hidden', y > lastY);
    }
    if (Math.abs(y - lastY) > 6) lastY = y;
  }

  // Mobile : barre « Réserver une visio » après le premier écran
  var bar = null;
  var blocked = new Set();
  if (!onBooking) {
    bar = document.createElement('div');
    bar.className = 'msd-sticky-cta';
    bar.innerHTML = '<a class="msd-sticky-cta__book" href="' + bookUrl + '">' + (en ? 'Book a video call' : 'Réserver une visio') + '</a>' +
      '<a class="msd-sticky-cta__wa" href="https://wa.me/33783141287" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i></a>';
    document.body.appendChild(bar);
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) blocked.add(e.target); else blocked.delete(e.target); });
        updateBar();
      });
      document.querySelectorAll('footer.site-footer, .booking-section, #rdv, #creneau, form.contact-form, form.hero-quote:not([hidden])').forEach(function (el) { io.observe(el); });
    }
  }
  function updateBar() {
    if (!bar) return;
    var cookie = document.getElementById('cookie-consent');
    var cookieOn = cookie && !cookie.hidden && cookie.offsetParent !== null;
    var show = window.scrollY > window.innerHeight * 0.6 && !blocked.size && !cookieOn &&
      !document.querySelector('.msd-ask.is-visible, .nav-menu.is-open') &&
      !document.documentElement.classList.contains('msd-chat-open');
    bar.classList.toggle('is-visible', show);
  }

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { ticking = false; headerOnScroll(); updateBar(); });
  }, { passive: true });
  document.addEventListener('click', function () { setTimeout(updateBar, 50); }, true);
  setInterval(updateBar, 800);
  headerOnScroll();
  updateBar();
})();
