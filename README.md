# Dotchi – どっち? Alltags-Vergleiche als Shorts

> Beschreibt die Technik des alten Kurzformats. Was für neue Videos gilt, steht in `CLAUDE.md`.

**Dotchi** (jap. どっち, „welches von beiden?“) vergleicht Dinge aus dem Alltag – Kaffee to go vs. Zuhause,
Auto vs. Fahrrad, Abos, Standby, Bildschirmzeit … – und sagt am Ende klar, was die **bessere Wahl** ist.
Gesichtslos, mit Grafik, hochzählenden Zahlen, Balken, KI-Stimme (ElevenLabs) und leiser Musik.

- **Kanäle:** `@dotchitv` auf TikTok, Instagram und YouTube
- **Format:** 1080 × 1920, 30 fps, H.264 + AAC, Lautheit −14 LUFS, ca. 20–30 Sekunden, nahtloser Loop
- **Ziel:** viral gehen – Hook in der ersten Sekunde, klares Urteil, Kommentar- und Teil-Frage am Ende

---

## Einrichtung am Mac (einmalig)

```bash
cd ~/Documents
git clone https://github.com/Hussein875/dotchitv.git
cd dotchitv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 generate.py --check
```

- **ElevenLabs-Schlüssel:** in ElevenLabs (Entwickler → API-Schlüssel, nur „Text zu Sprache“) kopieren, dann
  `pbpaste > ~/.elevenlabs && chmod 600 ~/.elevenlabs`. Der Schlüssel liegt nur auf dem Mac, nie im Repo.
- **Google Drive:** Ordner **„Dotchi Videos“** in „Meine Ablage“ anlegen und per Link freigeben
  („Jeder mit dem Link“, Betrachter). Mit Google Drive für Desktop kopiert der Generator jedes Video automatisch dorthin.
- **Metricool:** Marke **„Dotchi TV“** mit TikTok, Instagram und YouTube von `@dotchitv`. Die CSV importierst du,
  während oben rechts **Dotchi TV** ausgewählt ist – die Spalte „Brand name“ bleibt leer (`metricool.marke`),
  ein abweichender Name würde die Beiträge nur als Entwurf importieren.

## Wochen-Routine

| Wann | Wer | Was |
|---|---|---|
| jederzeit | du | Ideen in `IDEEN.md` eintragen (auf GitHub → Stift-Symbol) oder Claude schreiben |
| Fr | Cloud | 21 neue Vergleiche (3 pro Tag): zuerst offene Ideen aus `IDEEN.md`, dann nach `REDAKTIONSPLAN.md` |
| So früh | Cloud | rendert seit 09.12.2026 alle fehlenden Videos selbst (mit Stimme), verkleinert sie mit `fuer_drive.sh` auf höchstens 3,1 MB und lädt sie in den Drive-Ordner – der Mac wird nicht mehr gebraucht. Danach plant sie die nächste Woche (Montag bis Sonntag), trägt die Posts direkt in Metricool ein (Instagram und TikTok, YouTube seit 04.12.2026 aus) und legt die Übersicht `postingplan_dotchi_….xlsx` in den Drive-Ordner |
| So | **du** | nichts – nur wenn die Aufgabe meldet, dass Metricool nicht erreichbar war: `metricool_dotchi_….csv` aus Drive importieren (Kalender → ⋮ → CSV importieren), spätestens Montag 12:30 |

## Automatik am Mac (nicht mehr nötig seit 09.12.2026 – die Cloud rendert)

```bash
~/Documents/dotchitv/tools/automatik_einrichten.sh
```

Danach startet `woche.sh` **jeden Freitag um 21 Uhr von selbst** (Samstag 21 Uhr als Nachholtermin), hält den Mac
dabei wach und meldet sich mit einer Mitteilung („✅ Fertig“ oder „❌ Fehler“). Wer will, lässt den Mac zusätzlich
um 20:55 aufwachen (fragt einmal nach dem Passwort). War der Mac aus, holt er es beim nächsten Aufwachen nach.
Protokoll: `~/Library/Logs/dotchi_woche.log`. Abschalten: `launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/de.dotchitv.woche.plist`.

## Befehle

```bash
python3 generate.py                 # alle Vergleiche rendern, die noch kein Video haben
python3 generate.py --id 3 7        # nur diese (auch neu rendern)
python3 generate.py --vorschau      # Kontaktbögen aller Szenen ohne Stimme (keine Credits) → output/*_vorschau.png
python3 generate.py --ohne-stimme   # Video nur mit Musik und Effekten
python3 generate.py --liste         # Status: neu / gerendert / geplant / gepostet
python3 generate.py --doppelte      # ähnliche Vergleiche finden (gleiches Konzept, fast gleicher Titel)
python3 generate.py --uebersicht    # Excel mit allen Vergleichen + Ideen → output/uebersicht_dotchi.xlsx
python3 generate.py --drive         # fertige Videos (noch einmal) nach Google Drive kopieren
python3 generate.py --plan 7        # Posting-Plan + Metricool-CSV (lokal; 12:30, 17:30, 20:30 Uhr)
python3 generate.py --plan 7 --nur-drive   # dasselbe in der Cloud: fertig ist, was in drive_links.json steht
python3 generate.py --metricool-posts 2026-12-07 2026-12-13   # geplante Posts als JSON für Metricools API (Cloud-Aufgabe)
                                    # (beide höchstens 14 Tage im Voraus: config.json → plan.max_tage_voraus)
python3 generate.py --check         # Installation prüfen
python3 generate.py --datei test_geschichte.json --id 900   # Test-Geschichte „Max vs. Tim“ rendern (nicht im Plan)
python3 karussell.py 22 26         # Foto-Karussell (TikTok/Instagram) aus den Szenen eines Vergleichs → output/karussell/
python3 tools/logo.py               # Marke, Profilbilder (profilbild.png, profilbild_tiktok.png) und YouTube-Banner neu zeichnen
```

Ausgabe pro Vergleich in `output/`: `001_kaffee-to-go-vs-zuhause.mp4`, Vorschaubild `.png` und `_caption.txt`.
Gesprochene Sätze werden in `.stimmen-cache/` zwischengespeichert – neu rendern kostet keine Credits,
nur geänderte Sätze werden neu gesprochen.

## Dateien

| Datei | Inhalt | Wer ändert sie |
|---|---|---|
| `IDEEN.md` | deine Ideen für neue Vergleiche – werden freitags zuerst umgesetzt | du (auf GitHub) |
| `REDAKTIONSPLAN.md` | welches Thema wann: Mischung (70 % Geld), Tagesablauf, Trends, Saison, Qualitätsregeln | du / Claude |
| `TRENDS.md` | anstehende Trends und Anlässe – gemeinsam für Dotchi und IQKnacker | du / Cloud-Aufgaben |
| `vergleiche.json` | alle Videos (Szenen, Texte, Zahlen) | Cloud-Aufgabe / Hand |
| `config.json` | Stimme, Lautstärken, Themen-Farben, Hashtags, Uhrzeiten, Metricool | Hand |
| `geplant.json` | geplante Termine je ID – vergangene gelten als gepostet | `--plan` (Cloud) |
| `drive_links.json` | Dateiname → Google-Drive-Datei-ID | Cloud-Aufgabe |

Der Mac verändert beim Rendern keine dieser Dateien – `git pull` klappt deshalb immer ohne Konflikte.

## Aufbau eines Vergleichs (`vergleiche.json`)

```json
{
  "id": 11,
  "titel": "Kaffee to go vs. Zuhause",          // auch YouTube-Titel (+ #shorts), max. ~90 Zeichen
  "thema": "geld",                               // geld | zeit | essen | strom | technik | alltag
  "konzept": "kaffee-to-go-vs-zuhause",          // Thema + Blickwinkel – zweimal dasselbe gilt als doppelt
  "caption": "Kaffee to go oder Zuhause – was kostet dich wirklich mehr? ☕🏠",
  "hashtags": ["#kaffee"],                       // 1–2 eigene; Themen- und Kanal-Hashtags kommen dazu
  "fuss": "Beispielrechnung · 3,50 € vs. 0,30 € · 220 Arbeitstage",   // Annahmen bzw. Quelle, immer sichtbar
  "quellen": ["https://…"],                      // optional, für echte Zahlen Pflicht
  "kommentar": "Dotchi ist Team A 😏 Wer hält dagegen? Schreib B 👇",  // erster Kommentar des Kanals (Metricool)
  "szenen": [ … ]                                // eine Szene pro gesprochenem Satz
}
```

Jede Szene hat `typ` und `sprich` (der gesprochene Satz – ohne `*`). Die Szene dauert so lange wie der Satz.

**Stimmen (seit 09.12.2026):** Erzähler ist Jan (ElevenLabs, Modell `eleven_v4`). Mit `"sprecher": "<figur>"` spricht
eine Figur ihren Satz selbst – mit ihrer Stimme aus `config.json` → `stimme.figuren_stimmen` (Max = Lenny, Tim = Lars,
Dotchi = Christian) oder `"stimme": "<name>"` bei der Figur unter `figuren`. Verfügbare Stimmen: `stimme.besetzung`
(jan, laura, anna, ela, lenny, christian, lars). Regieanweisungen in eckigen Klammern im `sprich` steuern die Emotion,
z. B. `[excited]`, `[laughs]`, `[sarcastic]`, `[whispers]`, `[sighs]` – sparsam, höchstens eine pro Satz.
Im Bildtext markiert `*so*` die Akzentfarbe. Szenentypen:

| Typ | Felder | Wirkung |
|---|---|---|
| `titel` | `zeilen`: `["Text", Größe]` oder `"Text"`, optional `verzoegerung`, `y` | große Zeilen nacheinander (Hook, Pointe) |
| `vs` | `kopf`, `links`/`rechts`: `emoji`, `name`, `farbe`, `wert`, optional `einheit` (Standard €), `dezimalen`, `unter`; optional `balken: true` | zwei Karten; mit `balken` zählen Balken und Zahlen hoch |
| `zahl` | `oben`, `wert`, optional `einheit`, `dezimalen`, `farbe`, `unten` (Zeilen), `unten_ab` | große hochzählende Zahl mit „Ching“ |
| `liste` | `zeilen`, optional `kopf`, `abstand`, `letzte_gross` | Rechenweg, Perspektiven, Kommentar-Frage |
| `urteil` | `links`/`rechts` (`emoji`, `name`), `gewinner`: `links`/`rechts`, optional `spruch`, `kopf`, `stempel`, `dotchi: false` | „Dotchi?“ – das Maskottchen fliegt als Münzwurf herein und zeigt auf den Gewinner; der bekommt den Stempel **BESSERE WAHL**, der Verlierer ❌ |
| `bild` | `ort` (`strasse`, `cafe`, `zimmer`, `abend`, `kueche`, `buero`, `eiszeit`, `hoehle`, `strand`, `neutral`), `text`, `figuren`: Liste aus `wer`, `x` (0–1), `stimmung` (`normal`, `freut`, `traurig`, `staunt`), `pose` (`steht`, `haelt`, `winkt`, `jubelt`), optional `haelt` (Emoji), `blase` (Emoji), `sagt` (Sprechblase mit Text, höchstens ~35 Zeichen; `sagt_ab` = Sekunde), `spiegeln` | gezeichnete Geschichten-Szene (`figuren.py`); das Aussehen der Figuren steht einmal im Eintrag unter `figuren`. Mit `"wer": "dotchi"` spielt das Maskottchen mit (Stimmungen siehe unten) |
| `raten` | `frage`, `optionen` (2–3 Antworten), `richtig` (`"A"`, `"B"`, `"C"`), optional `emoji`, `sekunden` (Standard 5, gekappt auf video.tempo.raten_max_sekunden = 3), `stempel`, `dotchi` (Stimmung nach der Auflösung) | Preis-Raten: Frage und Antworten, dann Countdown mit Ticken, dann wird die richtige Antwort grün und bekommt den Stempel. Die Szene läuft so lange wie der gesprochene Satz + Countdown – `sprich` endet mit „Du hast drei Sekunden.“ |
| `reihen` | `reihen`: 2–6 Zeilen aus `name`, `wert` (optional `einheit`, `dezimalen`, `farbe`), optional `kopf`, `einheit`, `farbe`, `hervor` (Nummer der goldenen Zeile), `unten`, `umgekehrt` (letzte Zeile zuerst, für Ranglisten), `balken: false` | Zeilen mit Balken, die nacheinander hochzählen – z. B. nach Alter („mit 18 / mit 30 / mit 50“), nach Jahren oder als Rangliste |

**Maskottchen Dotchi** (`maskottchen.py`): die goldene Münze mit Gesicht. Sie fällt in jeder `urteil`-Szene das Urteil
und winkt von selbst unter der Kommentar-Frage am Ende. Zusätzlich reagiert sie in `titel`-, `zahl`- und `liste`-Szenen,
wenn dort `"dotchi": "<stimmung>"` steht (`normal`, `denkt`, `freut`, `staunt`, `genervt`, `zwinkert`, `traurig`) –
z. B. `"dotchi": "staunt"` bei der größten Zahl des Videos oder `"dotchi": "denkt"` im Hook. In `zahl`-Szenen schaut
Dotchi erst zu und wechselt die Miene, wenn die Zahl fertig hochgezählt ist.

Für alle: `min` (Mindestdauer in s), `ching` (Zeitpunkt des Kassen-Sounds in s). Farben: `rot`, `gruen`, `gold`,
`blau`, `lila`, `orange`, `grau` oder Hex. Bewährter Ablauf: **Hook → Preis pro Stück (vs) → pro Jahr (vs mit
Balken) → Unterschied (zahl) → Urteil → Kommentar-Frage (liste)**. Einfache Emojis nutzen (keine
zusammengesetzten wie 👨‍🍳).

## Regeln für Inhalte

- **Zahlen stimmen immer.** Jede Rechnung wird nachgerechnet. Echte Daten nur mit Quelle und Stand
  (`fuss` + `quellen`), sonst klar als **Beispielrechnung** mit den Annahmen im `fuss`.
- **Keine Finanz- oder Anlageberatung**, keine Werbung, keine Markennamen schlechtmachen.
- **Tabu:** Politik, Wahlen, Kriege, Katastrophen, Kriminalität, Krankheiten, reale Personen.
- **Klares Urteil** – „kommt drauf an“ geht nicht viral. Auch positive Pointen sind okay („Lohnt sich absolut 😋“).
- **Gesprochener Text:** kurz, frech, natürlich. Kommazahlen ausschreiben („drei Euro fünfzig“), ganze Zahlen
  als Ziffern sind okay („770 Euro“). Am Ende immer eine Kommentar-Frage.
- „KI-generiert“ setzt der CSV-Import für TikTok und YouTube automatisch (KI-Stimme). Für Instagram hat die Metricool-Vorlage keine Spalte – dort muss das Kennzeichen in Metricool (Instagram-Voreinstellungen) gesetzt werden.
