#!/usr/bin/env python3
"""Dotchi-Generator: macht aus vergleiche.json fertige Shorts (1080x1920, 30 fps, H.264) mit ElevenLabs-Stimme.

    python generate.py                 # alle Vergleiche rendern, die noch kein Video haben
    python generate.py --id 3 7        # nur diese (auch neu rendern)
    python generate.py --vorschau      # Kontaktbögen ohne Stimme (kostet keine Credits)
    python generate.py --doppelte      # ähnliche Vergleiche finden (gleiches Konzept, fast gleicher Titel)
    python generate.py --plan 7        # Posting-Plan + Metricool-CSV
    python generate.py --check         # Installation prüfen

Inhalte stehen nur in vergleiche.json, geplante Termine in geplant.json, Drive-Links in drive_links.json.
Der Generator verändert keine dieser Dateien beim Rendern – „gerendert“ heißt: Video liegt in output/.
"""

import argparse
import csv
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

BASIS = os.path.dirname(os.path.abspath(__file__))
CONFIG_DATEI = os.path.join(BASIS, "config.json")
VERGLEICHE_DATEI = os.path.join(BASIS, "vergleiche.json")
GEPLANT_DATEI = os.path.join(BASIS, "geplant.json")
LINKS_DATEI = os.path.join(BASIS, "drive_links.json")
CACHE = os.path.join(BASIS, ".stimmen-cache")
SZENEN_TYPEN = {"titel": ["zeilen"], "vs": ["links", "rechts"], "zahl": ["oben", "wert"], "liste": ["zeilen"],
                "urteil": ["links", "rechts", "gewinner"], "bild": ["ort"],
                "raten": ["frage", "optionen", "richtig"], "reihen": ["reihen"]}
WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def lade_json(pfad, standard=None):
    if standard is not None and not os.path.exists(pfad):
        return standard
    with open(pfad, encoding="utf-8") as f:
        return json.load(f)


def speichere_json(pfad, daten):
    tmp = pfad + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, pfad)


def pakete_pruefen():
    try:
        import numpy  # noqa: F401
        import PIL  # noqa: F401
        import imageio_ffmpeg  # noqa: F401
    except ImportError:
        sys.exit("✗ Pakete fehlen. Bitte ausführen:  pip install -r requirements.txt")


def slug(text):
    ersetzt = text.lower().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}))
    return re.sub(r"[^a-z0-9]+", "-", ersetzt).strip("-")[:40]


def dateiname(v):
    return f"{v['id']:03d}_{slug(v['titel'])}"


# ---------------------------------------------------------------- Prüfen

def pruefe(vergleiche, cfg):
    fehler, ids = [], set()
    for i, v in enumerate(vergleiche):
        name = f"Vergleich {v.get('id', f'#{i + 1}')}"
        for feld in ("id", "titel", "thema", "szenen"):
            if feld not in v:
                fehler.append(f"{name}: Feld „{feld}“ fehlt")
        if "id" in v:
            if v["id"] in ids:
                fehler.append(f"{name}: ID kommt doppelt vor")
            ids.add(v["id"])
        if v.get("thema") and v["thema"] not in cfg["themen"]:
            fehler.append(f"{name}: unbekanntes Thema „{v['thema']}“ (erlaubt: {', '.join(cfg['themen'])})")
        for j, sz in enumerate(v.get("szenen", []), start=1):
            typ = sz.get("typ")
            if typ not in SZENEN_TYPEN:
                fehler.append(f"{name}, Szene {j}: unbekannter Typ „{typ}“")
                continue
            for feld in ["sprich"] + SZENEN_TYPEN[typ]:
                if feld not in sz:
                    fehler.append(f"{name}, Szene {j} ({typ}): Feld „{feld}“ fehlt")
            if typ == "urteil" and sz.get("gewinner") not in ("links", "rechts"):
                fehler.append(f"{name}, Szene {j}: „gewinner“ muss links oder rechts sein")
            if typ == "vs":
                for seite in ("links", "rechts"):
                    if not isinstance(sz.get(seite, {}).get("wert"), (int, float)):
                        fehler.append(f"{name}, Szene {j}: {seite}.wert muss eine Zahl sein")
            if typ == "raten":
                optionen = sz.get("optionen")
                if not isinstance(optionen, list) or not 2 <= len(optionen) <= 3:
                    fehler.append(f"{name}, Szene {j}: „optionen“ braucht 2 oder 3 Antworten")
                elif str(sz.get("richtig", "")).upper() not in list("ABC"[:len(optionen)]):
                    fehler.append(f"{name}, Szene {j}: „richtig“ muss der Buchstabe der richtigen Antwort sein (A, B, C)")
            if typ == "reihen":
                reihen = sz.get("reihen")
                if not isinstance(reihen, list) or not 2 <= len(reihen) <= 6 or not all(
                        isinstance(r, dict) and "name" in r and isinstance(r.get("wert"), (int, float)) for r in reihen):
                    fehler.append(f"{name}, Szene {j}: „reihen“ braucht 2 bis 6 Zeilen mit „name“ und „wert“ (Zahl)")
            if "*" in sz.get("sprich", ""):
                fehler.append(f"{name}, Szene {j}: im gesprochenen Text („sprich“) keine *Sternchen*")
        if v.get("szenen") and v["szenen"][-1].get("typ") != "liste":
            print(f"⚠ {name}: letzte Szene ist keine Kommentar-Frage (liste) – absichtlich?")
    if fehler:
        sys.exit("✗ Fehler in vergleiche.json:\n  " + "\n  ".join(fehler))


def check(cfg):
    import importlib
    print(f"Python:  {sys.version.split()[0]}", "✓" if sys.version_info >= (3, 8) else "✗ (mind. 3.8 nötig)")
    for paket in ("numpy", "PIL", "imageio_ffmpeg", "openpyxl", "certifi"):
        try:
            importlib.import_module(paket)
            print(f"{paket + ':':<9}✓")
        except ImportError:
            print(f"{paket + ':':<9}✗ fehlt → pip install -r requirements.txt")
    from audio import SCHLUESSEL_DATEI
    print(f"Stimme:  {'✓ Schlüssel in ' + SCHLUESSEL_DATEI if os.path.exists(SCHLUESSEL_DATEI) else '✗ kein Schlüssel – pbpaste > ~/.elevenlabs && chmod 600 ~/.elevenlabs'}"
          f" (Voice-ID {cfg['stimme']['voice_id']})")
    drive = drive_ordner(cfg)
    print(f"Drive:   {'✓ ' + drive if drive else '– Ordner „' + cfg['ausgabe']['drive_ordner'] + '“ nicht gefunden (Google Drive für Desktop)'}")
    for name in ("Montserrat-ExtraBold.ttf", "Montserrat-Bold.ttf", "NotoColorEmoji.ttf"):
        print(f"Schrift: {name} {'✓' if os.path.exists(os.path.join(BASIS, 'assets/fonts', name)) else '✗'}")


# ---------------------------------------------------------------- Rendern

def erzeuge(v, cfg, mit_stimme=True):
    from PIL import Image
    from audio import SR, elevenlabs, ffmpeg, geschaetzte_dauer, mischen, stimme_fuer, straffen
    from renderer import B, H, Video
    from text import clamp

    ausgabe = os.path.join(BASIS, cfg["ausgabe"]["ordner"])
    os.makedirs(ausgabe, exist_ok=True)
    name = dateiname(v)
    video = Video(v, cfg)
    stimmen = [straffen(elevenlabs(s.daten["sprich"], cfg, CACHE, stimme_fuer(s.daten, v, cfg)), s.daten["sprich"], cfg)
               if mit_stimme else None for s in video.szenen]
    tempo = cfg["stimme"]["einstellungen"].get("speed", 1.0)
    straffung = cfg["stimme"].get("straffen")
    video.zeitplan([len(st) / SR if st is not None else geschaetzte_dauer(s.daten["sprich"], tempo, straffung)
                    for s, st in zip(video.szenen, stimmen)], cfg["video"]["loop"])
    fps = cfg["video"]["fps"]
    erster = video.frame(0).convert("RGB")
    erster.save(os.path.join(ausgabe, f"{name}.png"))
    start = time.time()
    roh = os.path.join(ausgabe, f".{name}.bild.mp4")
    prozess = subprocess.Popen([ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                "-s", f"{B}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                                "-crf", "18", "-pix_fmt", "yuv420p", roh], stdin=subprocess.PIPE)
    for i in range(int(video.dauer * fps)):
        t = i / fps
        bild = video.frame(t).convert("RGB")
        ueber = clamp((t - (video.dauer - cfg["video"]["loop"])) / cfg["video"]["loop"])
        if ueber > 0:  # Loop: die letzten Frames gehen in den ersten über
            bild = Image.blend(bild, erster, ueber)
        prozess.stdin.write(bild.tobytes())
    prozess.stdin.close()
    if prozess.wait() != 0:
        sys.exit("✗ FFmpeg ist beim Bild abgebrochen.")
    wav = os.path.join(ausgabe, f".{name}.wav")
    mischen(video, stimmen, cfg, wav, saat=v["id"])
    ziel = os.path.join(ausgabe, f"{name}.mp4")
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-i", roh, "-i", wav,
                    "-af", f"loudnorm=I={cfg['audio']['lautheit_lufs']}:TP=-1.5:LRA=11", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", ziel],
                   check=True)
    os.remove(roh)
    os.remove(wav)
    with open(os.path.join(ausgabe, f"{name}_caption.txt"), "w", encoding="utf-8") as f:
        f.write(caption_text(v, cfg) + "\n")
    drive = drive_ordner(cfg)
    if drive:
        nach_drive(ziel, drive)
    print(f"  ✓ {os.path.relpath(ziel, BASIS)}  ({video.dauer:.1f} s, {'mit' if mit_stimme else 'ohne'} Stimme, "
          f"{time.time() - start:.0f} s Renderzeit{', in Google Drive kopiert' if drive else ''})")
    zu_lang(v, video.dauer, cfg)
    spoiler_warnen(v)


def vorschau(v, cfg):
    from audio import geschaetzte_dauer
    from renderer import Video
    ausgabe = os.path.join(BASIS, cfg["ausgabe"]["ordner"])
    os.makedirs(ausgabe, exist_ok=True)
    video = Video(v, cfg)
    tempo = cfg["stimme"]["einstellungen"].get("speed", 1.0)
    video.zeitplan([geschaetzte_dauer(s.daten["sprich"], tempo, cfg["stimme"].get("straffen")) for s in video.szenen], cfg["video"]["loop"])
    pfad = os.path.join(ausgabe, f"{dateiname(v)}_vorschau.png")
    video.vorschau().save(pfad)
    print(f"  ✓ {os.path.relpath(pfad, BASIS)}  (~{video.dauer:.0f} s)")
    zu_lang(v, video.dauer, cfg)
    spoiler_warnen(v)


def zu_lang(v, dauer, cfg):
    """Warnt, wenn ein Video länger wird als gewollt – kurze Videos werden öfter zu Ende geschaut.
    Die Sprechzeit hängt an den gesprochenen Buchstaben: lange Zahlen im Sprechtext sind der häufigste Grund."""
    from audio import ausgeschrieben, geschaetzte_dauer
    grenze = cfg["video"].get("max_sekunden")
    if not grenze or dauer <= grenze:
        return
    tempo = cfg["stimme"]["einstellungen"].get("speed", 1.0)
    szenen = sorted(v["szenen"], key=lambda s: -geschaetzte_dauer(s["sprich"], tempo, cfg["stimme"].get("straffen")))[:2]
    print(f"  ⚠ {dauer:.0f} s – Ziel sind höchstens {grenze} s. Sprechtext kürzen und Zahlen runden "
          f"(die genaue Zahl steht im Bild). Längste Sätze:")
    for s in szenen:
        print(f"      ~{geschaetzte_dauer(s['sprich'], tempo, cfg['stimme'].get('straffen')):.0f} s, {len(ausgeschrieben(s['sprich']))} gesprochene "
              f"Buchstaben: {s['sprich'][:90]}")


def zahlen_in(text):
    """Alle Zahlen eines Textes in deutscher Schreibweise (1.234,5) – Jahreszahlen zählen nicht."""
    werte = []
    for roh in re.findall(r"\d[\d.]*(?:,\d+)?", str(text)):
        try:
            wert = float(roh.rstrip(".").replace(".", "").replace(",", "."))
        except ValueError:
            continue
        if not (1900 <= wert <= 2100 and wert.is_integer()):
            werte.append(wert)
    return werte


def szenen_zahlen(szene):
    """Zahlen, die eine Szene zeigt oder sagt (Werte, Texte, Optionen)."""
    werte = []
    for schluessel, inhalt in szene.items():
        if schluessel.startswith("_") or schluessel in ("typ", "farbe", "min", "abstand", "unten_ab", "sekunden",
                                                          "nachlauf", "groesse"):
            continue
        if isinstance(inhalt, (int, float)) and not isinstance(inhalt, bool):
            werte.append(float(inhalt))
        elif isinstance(inhalt, dict):
            werte += szenen_zahlen(inhalt)
        elif isinstance(inhalt, (list, tuple)):
            for x in inhalt:
                werte += szenen_zahlen(x) if isinstance(x, dict) else zahlen_in(x)
        elif isinstance(inhalt, str):
            werte += zahlen_in(inhalt)
    return werte


def spoiler(v):
    """Was die Caption vor der Pointe verrät: „Auflösung:“ oder Zahlen, die erst ab Szene 2 bzw. mit der Auflösung
    kommen. Wer die Pointe schon in der Caption liest, schaut nicht zu Ende und rät nicht mit."""
    caption = v.get("caption", "")
    funde = []
    if re.search(r"auflösung|lösung\s*:", caption, re.I):
        funde.append("„Auflösung“ steht in der Caption")
    erste = v["szenen"][0]
    praemisse = set()
    if erste["typ"] == "raten":
        richtig = "ABCD".index(str(erste["richtig"]).upper())
        pointe = zahlen_in(erste["optionen"][richtig])
        praemisse.update(zahlen_in(erste.get("frage", "")))
    else:
        pointe = []
        praemisse.update(szenen_zahlen(erste))
    for s in v["szenen"][1:]:
        pointe += szenen_zahlen(s)
    prozente = {float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?)\s*%", caption)}
    for wert in zahlen_in(caption):
        if (wert < 10 and wert not in prozente) or any(abs(wert - p) <= 0.01 * p for p in praemisse):
            continue
        if any(abs(wert - p) <= 0.02 * max(p, 1) for p in pointe):
            funde.append(f"Caption nennt {wert:g} – das zeigt erst das Video")
    return list(dict.fromkeys(funde))


def spoiler_warnen(v):
    for fund in spoiler(v):
        print(f"  ⚠ Spoiler: {fund}. Caption als Frage formulieren, Ergebnis weglassen.")


# ---------------------------------------------------------------- Texte

def caption_text(v, cfg):
    tags = [t for t in cfg["themen"][v["thema"]].get("hashtags", [])[:2]] + v.get("hashtags", []) \
        + cfg["hashtags_allgemein"]
    eindeutig = list(dict.fromkeys(tags))
    hinten = cfg["hashtags_allgemein"]
    anzahl = min(cfg["hashtags_anzahl"], 5)  # Instagram erlaubt seit 12/2025 höchstens 5 Hashtags
    vorne = [t for t in eindeutig if t not in hinten][:max(0, anzahl - len(hinten))]
    return f"{v.get('caption', v['titel'])}\n\n{' '.join(vorne + hinten)}"


def youtube_titel(v):
    titel = v["titel"].replace("<", "").replace(">", "").strip()
    return titel + " #shorts" if len(titel) + 8 < 100 else titel[:99]


# ---------------------------------------------------------------- Google Drive

def drive_ordner(cfg):
    wert = cfg["ausgabe"].get("drive_ordner")
    if not wert:
        return None
    pfad = os.path.expanduser(wert)
    if os.path.isabs(pfad):
        return pfad if os.path.isdir(pfad) else None
    muster = [os.path.expanduser(f"~/Library/CloudStorage/GoogleDrive-*/*/{wert}"),
              os.path.expanduser(f"~/Google Drive/{wert}"), os.path.expanduser(f"~/Google Drive/*/{wert}")]
    treffer = [t for m in muster for t in glob.glob(m) if os.path.isdir(t)]
    return treffer[0] if treffer else None


def nach_drive(video, ziel):
    kopie = os.path.join(ziel, os.path.basename(video))
    if os.path.exists(kopie) and os.path.getsize(kopie) == os.path.getsize(video) \
            and os.path.getmtime(kopie) >= os.path.getmtime(video):
        return False
    shutil.copy2(video, kopie)
    return True


def drive_link(cfg, v):
    """Öffentlicher Drive-Link: Datei-ID über Google Drive für Desktop (macOS) oder aus drive_links.json."""
    datei = dateiname(v) + ".mp4"
    datei_id = None
    drive = drive_ordner(cfg)
    if drive and os.path.exists(os.path.join(drive, datei)) and shutil.which("xattr"):
        try:
            datei_id = subprocess.run(["xattr", "-p", "com.google.drivefs.item-id#S", os.path.join(drive, datei)],
                                      capture_output=True, text=True, timeout=10).stdout.strip() or None
        except (OSError, subprocess.SubprocessError):
            pass
    datei_id = datei_id or lade_json(LINKS_DATEI, {}).get(datei)
    return f"https://drive.google.com/file/d/{datei_id}/view?usp=sharing" if datei_id else None


# ---------------------------------------------------------------- Posting-Plan

def termine_laden(vergleiche):
    termine = lade_json(GEPLANT_DATEI, {})
    for v in vergleiche:
        v["termin"] = termine.get(str(v["id"]))


def plan_tage_begrenzen(tage, start, cfg, heute=None):
    """Nie weiter als plan.max_tage_voraus (Standard 14) Tage im Voraus planen – so kommen Verbesserungen
    schnell in die Videos statt erst nach Wochen. Gibt die erlaubte Zahl Tage zurück (0 = nichts zu tun)."""
    heute = heute or datetime.date.today()
    max_tage = cfg.get("plan", {}).get("max_tage_voraus", 14)
    grenze = heute + datetime.timedelta(days=max_tage)
    erlaubt = min(tage, (grenze - start).days + 1)
    if erlaubt <= 0:
        print(f"✓ Nichts zu planen: Der {start:%d.%m.} liegt mehr als {max_tage} Tage in der Zukunft "
              f"(Plan höchstens bis {grenze:%d.%m.}, config.json → plan.max_tage_voraus). Keine CSV nötig.")
        return 0
    if erlaubt < tage:
        print(f"ℹ Nur {erlaubt} statt {tage} Tage geplant: höchstens {max_tage} Tage im Voraus "
              f"(bis {grenze:%d.%m.}, config.json → plan.max_tage_voraus).")
    return erlaubt


def posting_plan(vergleiche, cfg, tage, uhrzeiten, start, nur_drive):
    """Verteilt fertige, noch nicht verplante Videos auf Tage und Uhrzeiten; Termine landen in geplant.json."""
    ausgabe = os.path.join(BASIS, cfg["ausgabe"]["ordner"])
    os.makedirs(ausgabe, exist_ok=True)
    links = lade_json(LINKS_DATEI, {})
    if not nur_drive:  # lokal darf ein Plan für denselben Zeitraum neu vergeben werden
        for v in vergleiche:
            if v.get("termin") and v["termin"][:10] >= start.isoformat() \
                    and v["termin"] > f"{datetime.datetime.now():%Y-%m-%d %H:%M}":
                v["termin"] = None
    fertig = [v for v in vergleiche if not v.get("termin")
              and (dateiname(v) + ".mp4" in links if nur_drive
                   else os.path.exists(os.path.join(ausgabe, dateiname(v) + ".mp4")))]
    jetzt = datetime.datetime.now()
    # Plätze bis zum letzten schon vergebenen Termin sind belegt – nahtlos danach weitermachen
    belegt_bis = max((v["termin"] for v in vergleiche if v.get("termin")), default="")
    posts, zeilen, letztes_thema = [], [f"POSTING-PLAN Dotchi – {len(uhrzeiten)} Videos pro Tag", "=" * 44, ""], None
    for tag in range(tage):
        datum = start + datetime.timedelta(days=tag)
        for uhrzeit in uhrzeiten:
            platz = f"{datum.isoformat()} {uhrzeit}"
            if platz <= f"{jetzt:%Y-%m-%d %H:%M}" or platz <= belegt_bis or not fertig:
                continue
            # Reihenfolge wie in vergleiche.json (dort steht der Redaktionsplan); Geld darf öfter hintereinander
            # kommen, andere Themen möglichst nicht zweimal am Stück
            v = next((x for x in fertig if x["thema"] == "geld" or x["thema"] != letztes_thema), fertig[0])
            fertig.remove(v)
            letztes_thema = v["thema"]
            v["termin"] = f"{datum.isoformat()} {uhrzeit}"
            posts.append((v, datum, uhrzeit))
            zeilen += [f"{WOCHENTAGE[datum.weekday()]}, {datum:%d.%m.} um {uhrzeit} Uhr  →  {dateiname(v)}.mp4",
                       "", "Caption:", caption_text(v, cfg), "", "YouTube-Titel:", youtube_titel(v), "", "-" * 44, ""]
    if len(posts) < tage * len(uhrzeiten):
        zeilen.append(f"Hinweis: Nur {len(posts)} fertige, unverplante Videos – neue Vergleiche rendern.")
    with open(os.path.join(ausgabe, "postingplan.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(zeilen) + "\n")
    speichere_json(GEPLANT_DATEI, {str(v["id"]): v["termin"] for v in sorted(vergleiche, key=lambda x: x["id"])
                                   if v.get("termin")})
    ende = start + datetime.timedelta(days=tage - 1)
    for alt in glob.glob(os.path.join(ausgabe, "postingplan_dotchi*.xlsx")):
        os.remove(alt)
    excel = os.path.join(ausgabe, f"postingplan_dotchi_{start:%d.%m}-{ende:%d.%m}.xlsx")
    plan_als_excel(excel, posts, cfg)
    dateien, ohne_link = metricool_csv(ausgabe, cfg, posts, start, ende)
    print(f"✓ {len(posts)} Videos auf {start:%d.%m.}–{ende:%d.%m.} verteilt ({', '.join(uhrzeiten)} Uhr) "
          f"→ output/postingplan.txt und {os.path.basename(excel)}")
    for d in dateien:
        print(f"✓ {os.path.relpath(d, BASIS)} – in Metricool: Kalender → ⋮ → CSV importieren")
    if ohne_link:
        print(f"⚠ Kein Drive-Link für {len(ohne_link)} Video(s), fehlen in der CSV: {', '.join(ohne_link)}")
    if len(posts) < tage * len(uhrzeiten):
        print(f"⚠ Nur {len(posts)} von {tage * len(uhrzeiten)} Plätzen belegt – es fehlen fertige Videos.")


def plan_als_excel(pfad, posts, cfg):
    """Übersicht zum Abhaken: Datum, Uhrzeit, Video, Thema, YouTube-Titel, Caption, Annahmen."""
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    mappe = openpyxl.Workbook()
    blatt = mappe.active
    blatt.title = "Posting-Plan"
    spalten = [("Datum", 12), ("Tag", 5), ("Uhrzeit", 8), ("Video", 34), ("Thema", 9), ("YouTube-Titel", 42),
               ("Caption", 60), ("Annahmen / Quelle", 40), ("Eingeplant ✓", 13)]
    blatt.append([name for name, _ in spalten])
    for i, (_, breite) in enumerate(spalten, start=1):
        blatt.column_dimensions[openpyxl.utils.get_column_letter(i)].width = breite
    for zelle in blatt[1]:
        zelle.font = Font(bold=True, color="141418")
        zelle.fill = PatternFill("solid", fgColor="FFC83D")
    for v, datum, uhrzeit in posts:
        blatt.append([datum, WOCHENTAGE[datum.weekday()], uhrzeit, f"{dateiname(v)}.mp4", v["thema"], youtube_titel(v),
                      caption_text(v, cfg), v.get("fuss", ""), ""])
    for zeile in blatt.iter_rows(min_row=2):
        zeile[0].number_format = "DD.MM.YYYY"
        for zelle in zeile:
            zelle.alignment = Alignment(vertical="top", wrap_text=True)
    blatt.freeze_panes = "A2"
    blatt.auto_filter.ref = blatt.dimensions
    mappe.save(pfad)


def uebersicht_excel(vergleiche, cfg, ausgabe):
    """Alle Vergleiche mit Status plus offene Ideen aus IDEEN.md – verändert keine Repo-Dateien."""
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    jetzt = f"{datetime.datetime.now():%Y-%m-%d %H:%M}"
    mappe = openpyxl.Workbook()

    def blatt_anlegen(blatt, spalten):
        blatt.append([name for name, _ in spalten])
        for i, (_, breite) in enumerate(spalten, start=1):
            blatt.column_dimensions[openpyxl.utils.get_column_letter(i)].width = breite
        for zelle in blatt[1]:
            zelle.font = Font(bold=True, color="141418")
            zelle.fill = PatternFill("solid", fgColor="FFC83D")
        blatt.freeze_panes = "A2"

    blatt = mappe.active
    blatt.title = "Vergleiche"
    blatt_anlegen(blatt, [("ID", 6), ("Titel", 44), ("Thema", 9), ("Status", 12), ("Termin", 17),
                          ("Urteil", 26), ("Annahmen / Quelle", 50), ("Caption", 50)])
    for v in vergleiche:
        gerendert = os.path.exists(os.path.join(ausgabe, dateiname(v) + ".mp4"))
        status = ("gepostet" if v["termin"] <= jetzt else "geplant") if v.get("termin") else \
            ("gerendert" if gerendert else "neu")
        urteil = next((sz for sz in v["szenen"] if sz["typ"] == "urteil"), None)
        sieger = urteil[urteil["gewinner"]]["name"] if urteil else ""
        blatt.append([v["id"], v["titel"], v["thema"], status, v.get("termin") or "", sieger, v.get("fuss", ""),
                      v.get("caption", "")])
    blatt.auto_filter.ref = blatt.dimensions

    ideen = mappe.create_sheet("Ideen")
    blatt_anlegen(ideen, [("Status", 12), ("Idee", 80)])
    pfad_ideen = os.path.join(BASIS, "IDEEN.md")
    if os.path.exists(pfad_ideen):
        abschnitt = None
        for zeile in open(pfad_ideen, encoding="utf-8"):
            if zeile.startswith("## "):
                abschnitt = zeile[3:].strip()
            elif zeile.startswith("- ") and abschnitt in ("Offen", "Umgesetzt"):
                ideen.append([abschnitt, zeile[2:].strip()])
    for b in (blatt, ideen):
        for zeile in b.iter_rows(min_row=2):
            for zelle in zeile:
                zelle.alignment = Alignment(vertical="top", wrap_text=True)
    pfad = os.path.join(ausgabe, "uebersicht_dotchi.xlsx")
    mappe.save(pfad)
    print(f"✓ {os.path.relpath(pfad, BASIS)} – {len(vergleiche)} Vergleiche + Ideen")


# Spalten exakt wie in Metricools Vorlage (Kalender → ⋮ → CSV importieren → Vorlage herunterladen)
METRICOOL_SPALTEN = (
    "Text,Date,Time,Draft,Facebook,Twitter/X,LinkedIn,GBP,Instagram,Pinterest,TikTok,Youtube,Threads,Bluesky,"
    + ",".join(f"Picture Url {n}" for n in range(1, 11)) + ","
    + ",".join(f"Alt text picture {n}" for n in range(1, 11)) + ","
    "Document title,Shortener,Video Thumbnail Url,Video Cover Frame,Twitter/X Can reply,Twitter/X Type,"
    "Twitter/X Poll Duration minutes,Twitter/X Poll Option 1,Twitter/X Poll Option 2,Twitter/X Poll Option 3,"
    "Twitter/X Poll Option 4,Pinterest Board,Pinterest Pin Title,Pinterest Pin Link,Pinterest Pin New Format,"
    "Instagram Post Type,Instagram Show Reel On Feed,Instagram Trial Reel Share Automatically,Youtube Video Title,"
    "Youtube Video Type,Youtube Video Privacy,Youtube video for kids,Youtube AI generated content,"
    "Youtube notify subscribers,Youtube Video Category,Youtube Video Tags,Youtube playlist,GBP Post Type,"
    "Facebook Post Type,Facebook Title,First Comment Text,TikTok Title,TikTok disable comments,TikTok disable duet,"
    "TikTok disable stitch,TikTok Post Privacy,TikTok Branded Content,TikTok Your Brand,TikTok Auto Add Music,"
    "TikTok Photo Cover Index,TikTok musicId,TikTok music title,TikTok music author,TikTok music previewUrl,"
    "TikTok music thumbnailUrl,TikTok music soundVolume,TikTok music originalVolume,TikTok music startMillis,"
    "TikTok music endMillis,TikTok Ai generated content,LinkedIn Type,LinkedIn Poll Question,LinkedIn Poll Option 1,"
    "LinkedIn Poll Option 2,LinkedIn Poll Option 3,LinkedIn Poll Option 4,LinkedIn Poll Duration,"
    "LinkedIn Show link preview,LinkedIn Images as Carousel,Threads Reply Control,Threads Is Spoiler,"
    "Threads Post Type,Brand name").split(",")


def metricool_csv(ausgabe, cfg, posts, von, bis):
    mc = cfg["metricool"]
    ki = "true" if mc.get("ki_stimme") else "false"
    zeilen, ohne_link = [], []
    for v, datum, uhrzeit in posts:
        link = drive_link(cfg, v)
        if not link:
            ohne_link.append(dateiname(v) + ".mp4")
            continue
        werte = dict.fromkeys(METRICOOL_SPALTEN, "")
        werte.update({
            "Text": caption_text(v, cfg), "Date": datum.isoformat(), "Time": f"{uhrzeit}:00", "Draft": "false",
            "Facebook": "false", "Twitter/X": "false", "LinkedIn": "false", "GBP": "false", "Pinterest": "false",
            "Threads": "false", "Bluesky": "false", "Shortener": "false",
            "Instagram": "true", "TikTok": "true", "Youtube": "false", "Picture Url 1": link,  # YouTube seit 04.12.2026 aus
            "Instagram Post Type": "REEL", "Instagram Show Reel On Feed": "true",
            "Youtube Video Title": youtube_titel(v), "Youtube Video Type": "SHORT", "Youtube Video Privacy": "PUBLIC",
            "Youtube video for kids": "false", "Youtube AI generated content": ki,
            "Youtube notify subscribers": "true", "Youtube Video Category": mc.get("youtube_kategorie", "EDUCATION"),
            "Youtube Video Tags": ",".join(mc.get("youtube_tags", [])),
            "TikTok disable comments": "false", "TikTok disable duet": "false", "TikTok disable stitch": "false",
            "TikTok Post Privacy": "PUBLIC_TO_EVERYONE", "TikTok Branded Content": "false",
            "TikTok Your Brand": "false", "TikTok Auto Add Music": "false", "TikTok Ai generated content": ki,
            "Brand name": mc.get("marke", ""),
        })
        zeilen.append([werte[s] for s in METRICOOL_SPALTEN])
    for alt in glob.glob(os.path.join(ausgabe, "metricool*.csv")):
        os.remove(alt)
    dateien = []
    for teil in range(0, len(zeilen), 50):  # Metricool empfiehlt höchstens 50 Beiträge pro Datei
        nummer = f"_{teil // 50 + 1}" if len(zeilen) > 50 else ""
        pfad = os.path.join(ausgabe, f"metricool_dotchi_{von:%d.%m}-{bis:%d.%m}{nummer}.csv")
        with open(pfad, "w", encoding="utf-8-sig", newline="") as f:
            schreiber = csv.writer(f)
            schreiber.writerow(METRICOOL_SPALTEN)
            schreiber.writerows(zeilen[teil:teil + 50])
        dateien.append(pfad)
    return dateien, ohne_link



def erster_kommentar(v):
    """Erster Kommentar des Kanals unter dem Post (Wunsch 04.12.2026: mehr Kommentare). Ein leerer
    Kommentarbereich schreckt ab – ein eigener Kommentar mit Antwort-Vorlage senkt die Hürde.
    Steht im Eintrag `kommentar`, gilt der; sonst die Kommentar-Frage der letzten Szene."""
    if v.get("kommentar"):
        return v["kommentar"].strip()
    letzte = v["szenen"][-1] if v.get("szenen") else {}
    zeilen = letzte.get("zeilen") if letzte.get("typ") == "liste" else None
    if not zeilen:
        return ""
    text = " ".join(z if isinstance(z, str) else str(z[0]) for z in zeilen)
    return re.sub(r"\s+", " ", text.replace("*", "")).strip()


def metricool_posts(vergleiche, cfg, von, bis):
    """Die geplanten Posts vom Tag `von` bis `bis` (je einschließlich, JJJJ-MM-TT) als Daten für Metricools API
    (createScheduledPost der Marke „Dotchi TV“) – mit denselben Einstellungen wie die CSV. Gibt pro Post eine
    JSON-Zeile aus: id, termin, date (mit Zeitzone) und info (fertiger JSON-Text für das Feld `info`).
    Über die API verlangt TikTok einen Titel: Dort steht die Caption, wie bei einem normalen TikTok-Video."""
    from zoneinfo import ZoneInfo
    mc = cfg["metricool"]
    ki = bool(mc.get("ki_stimme"))
    zone = ZoneInfo("Europe/Berlin")
    posts = sorted((v for v in vergleiche if v.get("termin") and von <= v["termin"][:10] <= bis),
                   key=lambda v: v["termin"])
    for v in posts:
        link = drive_link(cfg, v)
        if not link:
            print(f"⚠ Kein Drive-Link für {dateiname(v)}.mp4 – Post übersprungen", file=sys.stderr)
            continue
        zeit = datetime.datetime.strptime(v["termin"], "%Y-%m-%d %H:%M").replace(tzinfo=zone)
        text = caption_text(v, cfg)
        info = {
            "autoPublish": True, "draft": False, "descendants": [], "firstCommentText": erster_kommentar(v),
            "hasNotReadNotes": False,
            "media": [link], "mediaAltText": [],
            "providers": [{"network": "instagram"}, {"network": "tiktok"}],  # YouTube seit 04.12.2026 aus
            "publicationDate": {"dateTime": f"{zeit:%Y-%m-%dT%H:%M:%S}", "timezone": "Europe/Berlin"},
            "shortener": False, "smartLinkData": {"ids": []}, "text": text,
            "instagramData": {"type": "REEL", "showReelOnFeed": True},
            "tiktokData": {"title": text, "disableComment": False, "disableDuet": False, "disableStitch": False,
                           "privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentThirdParty": False,
                           "commercialContentOwnBrand": False, "autoAddMusic": False, "isAigc": ki},
        }
        print(json.dumps({"id": v["id"], "termin": v["termin"], "date": zeit.isoformat(),
                          "info": json.dumps(info, ensure_ascii=False)}, ensure_ascii=False))


# ---------------------------------------------------------------- Kommandozeile

FUELLWOERTER = {"vs", "oder", "und", "der", "die", "das", "dem", "den", "ein", "eine", "einen", "im", "in", "am", "an",
                "mit", "für", "von", "zur", "zum", "so", "was", "wie", "viel", "dein", "deine", "du", "es", "ist",
                "kostet", "kosten", "wirklich", "heute", "jahr", "jahre", "jeden", "jedes", "tag", "mehr", "lange"}


def doppelte_finden(vergleiche):
    """Ähnliche Vergleiche: gleiches `konzept` (Thema + Blickwinkel, z. B. „doener-jahreskosten“) oder Titel mit
    fast denselben Kernwörtern. Gemeldet wird nur, wo noch etwas zu ändern ist – mindestens einer ist noch nicht
    verplant (hat keinen Termin)."""
    def kern(v):
        return {w for w in re.findall(r"[a-zäöüß0-9]+", v["titel"].lower()) if w not in FUELLWOERTER}

    treffer, gruppen = [], {}
    for v in vergleiche:
        if v.get("konzept"):
            gruppen.setdefault(v["konzept"], []).append(v)
    for konzept, liste in gruppen.items():
        if len(liste) > 1 and any(not v.get("termin") for v in liste):
            treffer.append((f"gleiches Konzept „{konzept}“", [v["id"] for v in liste]))
    for i, a in enumerate(vergleiche):
        for b in vergleiche[i + 1:]:
            ka, kb = kern(a), kern(b)
            if (not a.get("termin") or not b.get("termin")) and ka and kb and len(ka & kb) / len(ka | kb) >= 0.6:
                treffer.append(("fast gleicher Titel", [a["id"], b["id"]]))
    return treffer


def main():
    parser = argparse.ArgumentParser(description="Dotchi: erzeugt Vergleichs-Shorts aus vergleiche.json")
    parser.add_argument("--id", type=int, nargs="+", help="nur diese Vergleiche (auch wenn schon gerendert)")
    parser.add_argument("--alle", action="store_true", help="alle Vergleiche neu rendern")
    parser.add_argument("--vorschau", action="store_true", help="nur Kontaktbögen ohne Stimme (keine Credits)")
    parser.add_argument("--ohne-stimme", action="store_true", help="Video ohne Stimme (nur Musik und Effekte)")
    parser.add_argument("--liste", action="store_true", help="alle Vergleiche mit Status anzeigen")
    parser.add_argument("--doppelte", action="store_true", help="ähnliche Vergleiche anzeigen (Konzept, Titel)")
    parser.add_argument("--check", action="store_true", help="Installation prüfen")
    parser.add_argument("--datei", help="andere Inhalts-Datei statt vergleiche.json, z. B. test_geschichte.json")
    parser.add_argument("--uebersicht", action="store_true",
                        help="Excel mit allen Vergleichen (Status, Termin, Urteil) und Ideen → output/uebersicht_dotchi.xlsx")
    parser.add_argument("--drive", action="store_true", help="fertige Videos in den Google-Drive-Ordner kopieren")
    parser.add_argument("--plan", type=int, metavar="TAGE", help="Posting-Plan + Metricool-CSV für so viele Tage")
    parser.add_argument("--start", help="erster Tag für --plan (JJJJ-MM-TT); Standard: heute bzw. nach dem letzten Termin")
    parser.add_argument("--uhrzeiten", help="für --plan, z. B. 17:30,20:30 (Standard aus config.json)")
    parser.add_argument("--nur-drive", action="store_true",
                        help="für --plan ohne lokale Videos (Cloud): fertig ist, was in drive_links.json steht")
    parser.add_argument("--metricool-posts", nargs=2, metavar=("VON", "BIS"),
                        help="geplante Posts dieser Tage (JJJJ-MM-TT) als JSON-Zeilen für Metricools API")
    args = parser.parse_args()

    cfg = lade_json(CONFIG_DATEI)
    if args.check:
        check(cfg)
        return
    vergleiche = lade_json(os.path.join(BASIS, args.datei) if args.datei else VERGLEICHE_DATEI)
    pruefe(vergleiche, cfg)
    termine_laden(vergleiche)
    ausgabe = os.path.join(BASIS, cfg["ausgabe"]["ordner"])
    jetzt = f"{datetime.datetime.now():%Y-%m-%d %H:%M}"
    doppelte = doppelte_finden(vergleiche)
    if args.doppelte:
        for grund, ids in doppelte:
            print(f"⚠ doppelt ({grund}): Vergleich {', '.join(map(str, ids))}")
        if doppelte:
            sys.exit(1)
        print("✓ Keine doppelten Vergleiche")
        return
    if doppelte:
        print(f"⚠ {len(doppelte)} mögliche Doppelte – Details: python3 generate.py --doppelte")

    if args.liste:
        for v in vergleiche:
            gerendert = os.path.exists(os.path.join(ausgabe, dateiname(v) + ".mp4"))
            status = ("gepostet" if v["termin"] <= jetzt else f"geplant {v['termin']}") if v.get("termin") else \
                ("gerendert" if gerendert else "neu")
            print(f"{v['id']:>4}  {status:<24} {v['thema']:<8} {v['titel']}")
        return

    if args.uebersicht:
        os.makedirs(ausgabe, exist_ok=True)
        uebersicht_excel(vergleiche, cfg, ausgabe)
        return

    if args.drive:
        drive = drive_ordner(cfg)
        if not drive:
            sys.exit(f"✗ Drive-Ordner „{cfg['ausgabe']['drive_ordner']}“ nicht gefunden (Google Drive für Desktop?).")
        videos = [p for p in (os.path.join(ausgabe, dateiname(v) + ".mp4") for v in vergleiche) if os.path.exists(p)]
        neu = sum(nach_drive(p, drive) for p in videos)
        print(f"✓ {neu} von {len(videos)} Videos nach {drive} kopiert")
        return

    if args.metricool_posts:
        try:
            von, bis = (f"{datetime.date.fromisoformat(d)}" for d in args.metricool_posts)
        except ValueError:
            sys.exit("✗ --metricool-posts bitte so angeben: 2026-12-07 2026-12-13")
        metricool_posts(vergleiche, cfg, von, bis)
        return

    if args.plan:
        try:
            uhrzeiten = sorted(f"{datetime.datetime.strptime(u.strip(), '%H:%M'):%H:%M}"
                               for u in (args.uhrzeiten.split(",") if args.uhrzeiten else cfg["plan"]["uhrzeiten"])
                               if u.strip())
        except ValueError:
            sys.exit("✗ --uhrzeiten bitte so angeben: 17:30,20:30")
        if args.start:
            start = datetime.date.fromisoformat(args.start)
        else:
            letzter = max((v["termin"][:10] for v in vergleiche if v.get("termin")), default=None)
            start = datetime.date.today()
            if args.nur_drive and letzter:  # Cloud: nahtlos ab dem letzten verplanten Tag (freie Plätze dort zuerst)
                start = max(start, datetime.date.fromisoformat(letzter))
        tage = plan_tage_begrenzen(args.plan, start, cfg)
        if tage:
            posting_plan(vergleiche, cfg, tage, uhrzeiten, start, args.nur_drive)
        return

    pakete_pruefen()
    if args.id:
        auswahl = [v for v in vergleiche if v["id"] in args.id]
        fehlend = set(args.id) - {v["id"] for v in auswahl}
        if fehlend:
            sys.exit(f"✗ Vergleich(e) nicht gefunden: {', '.join(map(str, sorted(fehlend)))}")
    elif args.alle or args.vorschau:
        auswahl = vergleiche
    else:
        auswahl = [v for v in vergleiche if not os.path.exists(os.path.join(ausgabe, dateiname(v) + ".mp4"))]
    if not auswahl:
        print("Alles schon gerendert. Neue Vergleiche in vergleiche.json eintragen oder --id / --alle nutzen.")
        return
    print(f"{'Vorschau für' if args.vorschau else 'Erzeuge'} {len(auswahl)} Video(s) …")
    for v in auswahl:
        print(f"• {v['id']}: {v['titel']}")
        if args.vorschau:
            vorschau(v, cfg)
        else:
            erzeuge(v, cfg, mit_stimme=not args.ohne_stimme)
    print("Fertig.")


if __name__ == "__main__":
    main()
