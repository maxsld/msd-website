#!/bin/sh
# À lancer une fois, dans le dossier du site, après la mise en ligne de la V2 (message Telegram « Refonte V2 en ligne »).
# Le dossier local gardait hors de git le générateur V2 (lab/), les vidéos, l'étude de cas Céléritup et les images
# de partage 2027 : ils sont maintenant sur GitHub. Ce script les met de côté, retire leurs exclusions locales
# et récupère la version en ligne.
set -e
cd "$(dirname "$0")/.."
B="$HOME/Library/Application Support/msd-golive/avant-v2-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$B"
git stash push -m "avant-v2 (modifications locales non commitées)" || true
for p in lab assets/video realisations/celeritup en/work/celeritup; do
  if [ -e "$p" ]; then mkdir -p "$B/$(dirname "$p")"; mv "$p" "$B/$p"; fi
done
for f in assets/img/celeritup-*.webp assets/img/og-msd-media-2027.jpg assets/img/og-msd-media-2027-en.jpg \
  assets/img/template-landing-page-2027-*.webp assets/downloads/template-landing-page-2027-*.pdf; do
  if [ -e "$f" ]; then mkdir -p "$B/$(dirname "$f")"; mv "$f" "$B/$f"; fi
done
sed -i '' -e '/^\/lab\/$/d' -e '/^\/assets\/video\/$/d' -e '/^realisations\/celeritup\/$/d' \
  -e '/^en\/work\/celeritup\/$/d' -e '/^assets\/img\/celeritup-\*\.webp$/d' .git/info/exclude
git pull --rebase
echo ""
echo "Dossier à jour avec la V2 en ligne."
echo "Anciens fichiers locaux mis de côté dans : $B"
echo "Modifications non commitées mises de côté : git stash list (les reprendre avec git stash pop si besoin)."
