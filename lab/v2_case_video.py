"""Vidéo du hero des études de cas (lab/v2) : le site du client qui défile, à la place de l'image fixe.

Fichiers dans /assets/video/realisations/ : <slug>-1080.mp4, <slug>-720.mp4, <slug>-affiche.webp, <slug>-affiche-960.webp.
L'affiche est une vraie image de la page (référencement, affichage immédiat) ; la vidéo se pose dessus quand elle est prête.
La liste des études de cas concernées est VIDEOS, en haut de lab/v2_cases.py.
"""
import html as H
import os

DIR = '/assets/video/realisations/'
SUFFIXES = ('-1080.mp4', '-720.mp4', '-affiche.webp', '-affiche-960.webp')

VT = {'fr': ('Lire la vidéo', 'Mettre la vidéo en pause'), 'en': ('Play the video', 'Pause the video')}


def missing(root, slug):
    """Fichiers vidéo absents pour cette étude de cas (la page garde alors son image)."""
    return [slug + s for s in SUFFIXES if not os.path.isfile(os.path.join(root, DIR.strip('/'), slug + s))]


def alt_text(client, produit, lang):
    """« Le site de Nation Startup, réalisé par MSD Media » ; produit : nom de la landing page (titres Merz)."""
    if lang == 'en':
        return f'{client} {produit} landing page, built by MSD Media' if produit else f'{client} website, built by MSD Media'
    de = "d'" if client[:1].lower() in 'aeiouyéèêh' else 'de '
    if produit:
        return f'La landing page {produit} {de}{client}, réalisée par MSD Media'
    return f'Le site {de}{client}, réalisé par MSD Media'


def case_video(slug, depart, client, produit='', lang='fr'):
    """Bloc complet : styles, affiche, bouton et script."""
    v = DIR + slug
    lire, pause = VT[lang]
    alt = H.escape(alt_text(client, produit, lang), quote=True)
    return f"""{CASE_VIDEO_CSS}
      <figure class="cshow cshow--video" data-cvideo data-lg="{v}-1080.mp4" data-sm="{v}-720.mp4" data-start="{depart}">
        <img class="chero__img" src="{v}-affiche-960.webp" srcset="{v}-affiche-960.webp 960w, {v}-affiche.webp 1920w" sizes="(max-width: 1260px) calc(100vw - 36px), 1224px" alt="{alt}" width="1920" height="1080" loading="eager" fetchpriority="high">
        <button class="cvideo__btn" type="button" aria-label="{lire}" data-play="{lire}" data-pause="{pause}" hidden><svg class="cvideo__play" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1l10 6-10 6z" fill="currentColor"/></svg><svg class="cvideo__pause" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1h3.5v12H2zM8.5 1H12v12H8.5z" fill="currentColor"/></svg></button>
      </figure>
      {CASE_VIDEO_JS}"""


CASE_VIDEO_CSS = """<style>
.cshow--video { position: relative; aspect-ratio: 16 / 9; overflow: hidden; background: #efefef; border: 1px solid var(--divider); }
.cshow--video .chero__img, .cvideo__video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.cvideo__video { opacity: 0; transition: opacity .2s linear; }
.cvideo__video.is-on { opacity: 1; }
.cvideo__btn { position: absolute; z-index: 2; right: 16px; bottom: 16px; display: flex; align-items: center; justify-content: center; width: 40px; height: 40px; padding: 0; border: 0; border-radius: 0; background: var(--fg); color: #fff; cursor: pointer; transition: background .2s ease; }
.cvideo__btn[hidden] { display: none; }
.cvideo__btn:hover { background: #000; }
.cvideo__btn:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; box-shadow: 0 0 0 3px #fff; }
.cvideo__btn svg { width: 13px; height: 13px; }
.cvideo__pause, .is-playing .cvideo__play { display: none; }
.is-playing .cvideo__pause { display: block; }
@media (max-width: 600px) { .cvideo__btn { right: 8px; bottom: 8px; width: 36px; height: 36px; } .cvideo__btn svg { width: 11px; height: 11px; } }
</style>"""


CASE_VIDEO_JS = """<script>
(function () {
  // La vidéo est créée après le chargement de la page, quand la moitié du bloc est à l'écran : rien n'est téléchargé avant.
  // Elle part à l'image de l'affiche, puis tourne en boucle depuis le début. Elle se met en pause quand on la quitte.
  // Pas de lecture automatique si l'appareil demande moins d'animations ou de données : le bouton la lance.
  var f = document.querySelector('[data-cvideo]'), b = f.querySelector('.cvideo__btn');
  var start = parseFloat(f.getAttribute('data-start')) || 0, v = null, io = null;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
  var wanted = !still && 'IntersectionObserver' in window;   // faux dès que le visiteur met en pause
  function sync() {
    var on = !!v && !v.paused;
    f.classList.toggle('is-playing', on);
    b.setAttribute('aria-label', b.getAttribute(on ? 'data-pause' : 'data-play'));
  }
  function show() {   // attend la première image à l'instant de départ : l'affiche reste visible jusque-là
    if (!v.requestVideoFrameCallback) {
      v.addEventListener('timeupdate', function () { if (!v.seeking && v.currentTime >= start) v.classList.add('is-on'); });
      return;
    }
    v.requestVideoFrameCallback(function (now, frame) {
      if (v && frame.mediaTime >= start - .05) v.classList.add('is-on'); else if (v) show();
    });
  }
  function fail() {   // vidéo illisible : l'affiche reste, sans bouton
    if (io) io.disconnect();
    v.remove(); v = null; b.hidden = true;
  }
  function make() {
    v = document.createElement('video');
    v.className = 'cvideo__video'; v.playsInline = true; v.setAttribute('playsinline', '');
    v.muted = true; v.setAttribute('muted', ''); v.loop = true; v.preload = 'auto';
    v.setAttribute('aria-hidden', 'true');
    v.addEventListener('loadedmetadata', function () { v.currentTime = start + .01; });   // + .01 : tombe dans l'image voulue, pas juste avant
    v.addEventListener('play', sync); v.addEventListener('pause', sync); v.addEventListener('error', fail);
    v.src = f.getAttribute(window.innerWidth < 900 ? 'data-sm' : 'data-lg');
    f.insertBefore(v, b); show();
  }
  function play() {
    if (!v) make();
    var p = v.play(); if (p && p.catch) p.catch(sync);   // lecture refusée par le navigateur : le bouton propose de la lancer
    b.hidden = false; sync();
  }
  function init() {
    b.addEventListener('click', function () { wanted = !v || v.paused; if (wanted) play(); else v.pause(); });
    if (!wanted) b.hidden = false;
    if (!('IntersectionObserver' in window)) return;
    io = new IntersectionObserver(function (es) {
      var e = es[es.length - 1];
      if (e.intersectionRatio >= .5) { if (wanted) play(); }
      else if (!e.isIntersecting && v) v.pause();
    }, { threshold: [0, .5] });
    io.observe(f);
  }
  if (document.readyState === 'complete') init(); else window.addEventListener('load', init);
})();
</script>"""
