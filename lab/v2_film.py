"""Bloc « film de marque 2027 » (lab/v2) : affiche, lecture automatique sans le son quand le bloc est à l'écran, bouton pour la lecture avec le son.

Fichiers dans /assets/video/ (exclus de git en local jusqu'à la mise en ligne de la V2).
Utilisé par l'accueil V2 (copie à la main du même HTML), la page à propos, les pages ville et secteur.
"""

V = '/assets/video/film-msd-media-2027'

FILM_JS = """<script>
(function () {
  // Le film part tout seul, sans le son, quand on arrive dessus ; il se met en pause quand on le quitte.
  // Le bouton remet le film au début avec le son. Pas de lecture automatique si l'appareil demande moins d'animations ou de données.
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
  document.querySelectorAll('[data-film]').forEach(function (f) {
    var b = f.querySelector('.film__play'), v = null;
    if (!b) return;
    function make() {
      if (v) return v;
      var small = window.innerWidth < 900;
      v = document.createElement('video');
      v.className = 'film__video'; v.playsInline = true; v.setAttribute('playsinline', '');
      v.muted = true; v.setAttribute('muted', ''); v.preload = 'auto'; v.poster = f.getAttribute('data-poster');
      v.src = small ? f.getAttribute('data-sm') : f.getAttribute('data-lg');
      f.appendChild(v); f.classList.add('is-playing');
      return v;
    }
    function play() { var p = make().play(); if (p && p.catch) p.catch(function () {}); }
    function sound() {
      make(); v.muted = false; v.controls = true; if (v.ended) v.currentTime = 0;
      f.classList.add('has-sound'); play();
    }
    b.addEventListener('click', function () { if (v && !v.paused && v.muted) v.currentTime = 0; sound(); });
    if (still || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { if (!v || !v.ended) play(); }
        else if (v && !v.paused) v.pause();
      });
    }, { threshold: 0.5 }).observe(f);
  });
})();
</script>"""


FT = {
    'fr': ('MSD Media en 53 secondes.', 'Ce que nous faisons, pour qui, et ce qui vous revient à la livraison.',
           'Film MSD Media : design, textes, code et SEO', 'Lire le film MSD Media, 53 secondes, avec le son', 'Voir avec le son'),
    'en': ('MSD Media in 53 seconds.', 'What we do, who for, and what you get at delivery.',
           'MSD Media film: design, copy, code and SEO', 'Play the MSD Media film, 53 seconds, with sound', 'Watch with sound'),
}


def film_section(sid='film', lang='fr'):
    V = globals()['V'] + ('-en' if lang == 'en' else '')
    h2, sub, alt, aria, cta = FT[lang]
    return f"""<section class="sec sec--white film-sec" id="{sid}">
    <div class="wrap">
      <div class="split-head split-head--stack">
        <h2 class="h2">{h2}</h2>
        <p class="t17 muted">{sub}</p>
      </div>
      <div class="film" data-film data-lg="{V}-v2-1080.mp4" data-sm="{V}-v2-720.mp4" data-poster="{V}-affiche.webp">
        <img class="film__poster" src="{V}-affiche-960.webp" srcset="{V}-affiche-960.webp 960w, {V}-affiche.webp 1920w" sizes="(max-width: 1240px) 100vw, 1200px" alt="{alt}" width="1920" height="1080" loading="lazy">
        <button class="film__play" type="button" aria-label="{aria}"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1l11 6-11 6z" fill="currentColor"/></svg><span>{cta}</span><span class="film__time">0:53</span></button>
      </div>
    </div>
  </section>
  {FILM_JS}"""


FILM_CSS = """
/* ---- film de marque ---- */
.film { position: relative; aspect-ratio: 16 / 9; background: #efefef; border: 1px solid var(--divider); overflow: hidden; }
.film__poster { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
.film__play { position: absolute; left: 24px; bottom: 24px; display: inline-flex; align-items: center; gap: 12px; height: 52px; padding: 0 22px 0 18px; border: 0; background: var(--fg); color: #fff; font: inherit; font-size: 16px; cursor: pointer; transition: background .2s ease; }
.film__play:hover { background: #000; }
.film__play:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; }
.film__play svg { width: 13px; height: 13px; }
.film__time { color: rgba(255, 255, 255, .55); }
.film__video { position: absolute; left: -1px; top: -1px; width: calc(100% + 2px); height: calc(100% + 2px); max-width: none; object-fit: cover; background: #efefef; }
.film__video:fullscreen { object-fit: contain; background: #000; }
.film.is-playing .film__poster { display: none; }
.film.is-playing .film__play { z-index: 2; }
.film.has-sound .film__play { display: none; }
@media (max-width: 600px) { .film__play { left: 10px; bottom: 10px; height: 38px; padding: 0 13px 0 12px; font-size: 13px; gap: 8px; } .film__play svg { width: 10px; height: 10px; } }
"""
