#!/bin/bash
# Meilen-Content: Urlaubsmaterial verkleinern und in den Drive-Ordner „Meilen Clips“ legen,
# damit Claude es über die Drive-Verbindung laden kann (Grenze dort: 10 MB pro Datei).
#
#   Aufruf:  ~/Documents/dotchitv/tools/meilen_clips.sh "<Reiseordner>" ["Name im Zielordner"]
#   Beispiel: ~/Documents/dotchitv/tools/meilen_clips.sh "$HOME/Library/CloudStorage/GoogleDrive-*/Meine Ablage/Urlaub/Doha:Dubai 2025"
#   Tipp: Statt den Pfad zu tippen, den Ordner aus dem Finder ins Terminal ziehen.
#
# Videos → 720p, ohne Ton (Ton verwenden wir nie, er kann Stimmen enthalten), höchstens 60 s, unter 10 MB.
# Fotos/Screenshots → JPG, höchstens 2000 px. Die Originale bleiben unverändert.
set -e
QUELLE="${1%/}"
if [ -z "$QUELLE" ] || [ ! -d "$QUELLE" ]; then
  echo "✗ Bitte einen Ordner angeben, z. B.: $0 \"…/Urlaub/Kreta 2025\""; exit 1
fi
NAME="${2:-$(basename "$QUELLE")}"
NAME="${NAME//:/-}"   # „Doha:Dubai“ → „Doha-Dubai“

ABLAGE=""
for d in "$HOME"/Library/CloudStorage/GoogleDrive-*/"Meine Ablage" "$HOME"/Library/CloudStorage/GoogleDrive-*/"My Drive"; do
  [ -d "$d" ] && ABLAGE="$d" && break
done
[ -z "$ABLAGE" ] && { echo "✗ Google Drive für Desktop nicht gefunden."; exit 1; }
ZIEL="$ABLAGE/Meilen Clips/$NAME"
mkdir -p "$ZIEL"

FFMPEG="$(command -v ffmpeg || true)"
if [ -z "$FFMPEG" ] && [ -x "$HOME/Documents/dotchitv/.venv/bin/python" ]; then
  FFMPEG="$("$HOME/Documents/dotchitv/.venv/bin/python" -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')"
fi
[ -z "$FFMPEG" ] && { echo "✗ FFmpeg nicht gefunden."; exit 1; }

videos=0; fotos=0; uebersprungen=0
while IFS= read -r -d '' datei; do
  basis="$(basename "${datei%.*}")"
  endung="$(echo "${datei##*.}" | tr '[:upper:]' '[:lower:]')"
  case "$endung" in
    mov|mp4|m4v)
      ziel="$ZIEL/$basis.mp4"
      if [ -f "$ziel" ]; then uebersprungen=$((uebersprungen+1)); continue; fi
      echo "▶ $basis"
      "$FFMPEG" -nostdin -loglevel error -y -i "$datei" -t 60 -an \
        -vf "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)'" \
        -c:v libx264 -preset medium -crf 26 -maxrate 1200k -bufsize 2400k \
        -pix_fmt yuv420p -movflags +faststart "$ziel"
      videos=$((videos+1)) ;;
    heic|jpg|jpeg|png)
      ziel="$ZIEL/$basis.jpg"
      if [ -f "$ziel" ]; then uebersprungen=$((uebersprungen+1)); continue; fi
      sips -s format jpeg -s formatOptions 85 -Z 2000 "$datei" --out "$ziel" >/dev/null
      fotos=$((fotos+1)) ;;
  esac
done < <(find "$QUELLE" -type f -print0)

echo ""
echo "✓ $videos Videos und $fotos Fotos nach „Meilen Clips/$NAME“ ($uebersprungen schon vorhanden)."
echo "  Mac anlassen, bis Google Drive hochgeladen hat – dann Claude Bescheid sagen."
