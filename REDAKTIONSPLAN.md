# Redaktionsplan – welches Thema wann

> **Seit 28.12.2026 gilt `CLAUDE.md`.** Dotchi ist jetzt eine Serie mit mindestens 65 Sekunden und einem Video pro Tag.
> Alle Regeln unten zu Menge, Länge, Quoten und Wochenformaten stammen aus dem alten Kurzformat und bleiben nur zum Nachlesen stehen.
> Weiter gepflegt wird nur „📊 Erkenntnisse aus den Zahlen“.

Leitlinie für die Freitags-Aufgabe (und für dich). **3 Videos pro Tag** (12:30, 17:30, 20:30 Uhr) = **21 pro Woche**.
Geld und Zahlen ziehen am meisten – deshalb liegt der Schwerpunkt dort.

## 🎬 Phase 3: Geschichten, Witz, schnelle Fakten (seit 09.12.2026 – hat Vorrang vor allem darunter)

Wunsch des Nutzers: „Erzählungen, Witz, interessante Fakten – schnell, keine Langeweile. Es muss interessant sein!“
Die Zahlen geben ihm recht: Figuren-Videos (Max & Tim, Sketche) werden am seltensten weggewischt und am meisten
kommentiert. Seit 09.12. gibt es dafür echte Stimmen: Jan erzählt, Figuren sprechen selbst (siehe README „Stimmen“).

1. **Mindestens 11 von 21 Videos sind Geschichten mit Figuren** (`bild`-Szenen, Sprechblasen): Max & Tim,
   Sketche aus Büro, WG, Familie, Supermarkt, Date, Urlaub – Situationen, in denen man sich selbst oder einen
   Freund wiedererkennt. Der Rest: Preis-Raten, „Würdest du …?“, Mythos-Check, schnelle Fakten-Videos.
2. **Figuren sprechen selbst:** In Geschichten spricht mindestens eine Figur ihren Satz mit `"sprecher": "<figur>"`
   (Max = Lenny, Tim = Lars, Dotchi = Christian; neue Figuren bekommen unter `figuren` eine eigene `"stimme"`:
   Frauen `laura`, `anna` oder `ela`, Männer `lenny`, `lars` oder `christian`). Jan erzählt nur dazwischen.
   Abwechslung: nicht jede Woche dieselben Nebenfiguren und Stimmen.
3. **Jedes Video hat eine Pointe:** eine Wendung, ein trockener Spruch, eine Figur, die am Ende recht behält oder
   reinfällt. Gute Pointe = man will es jemandem schicken. Witz kommt aus der Situation, nie auf Kosten von
   Gruppen oder echten Personen.
4. **Pro Video ein Fakt, den kaum einer kennt** („Wusstest du …?“), belegt und mit Quelle im `fuss`. Lieber
   ein starker Fakt als drei mittelmäßige.
5. **Tempo:** spätestens alle 3 Sekunden ein neues Bild; kein Satz über ~60 Zeichen; 18–26 Sekunden. Der erste
   Satz startet mitten in der Szene („Max hat gerade 400 € verbrannt.“), keine Einleitung, kein „Heute schauen wir …“.
6. **Emotion statt Vorlesen:** Regieanweisungen `[excited]`, `[laughs]`, `[sarcastic]`, `[whispers]`, `[sighs]`
   sparsam einsetzen (höchstens eine pro Satz, nicht in jedem Satz) – vor allem bei Pointe und Wendung.
7. **Ersetzen erlaubt:** Ungeplante, noch nicht gerenderte Einträge (nicht in drive_links.json), die diese Regeln
   klar verfehlen (Texttafel ohne Figur, keine Pointe), darf die Freitags-Aufgabe umschreiben oder durch bessere
   ersetzen (ID behalten). Starke alte Videos (siehe Erkenntnisse) dürfen eine Fortsetzung bekommen.

## 🚀 Phase 2: viral gehen (seit 29.11.2026 – hat Vorrang vor den Regeln weiter unten)

Ausgewertet: 105 TikToks und rund 100 Instagram-Reels (25.10.–28.11.2026, Metricool). **Das Thema ist nicht das
Problem, die erste Sekunde ist es:** Auf TikTok landen fast alle Videos bei 200–300 Aufrufen (TikTok zeigt sie einer
Testgruppe und schiebt sie nicht weiter). Auf Instagram wischen im Schnitt **rund 70 % in den ersten 3 Sekunden** weg.
Kommentare und Shares sind fast null.

| Am wenigsten weggewischt (Instagram) | Am meisten weggewischt |
|---|---|
| Max & Tim Teil 1 (#23): 40 % · Teil 2 (#24): 45 % | 1 Mio. in 1-€-Münzen (#48): 96 % |
| Energy-Drink jeden Tag (#13): 45 % | Spülen per Hand: 94 % · Trockner: 91 % |
| 1 € pro Handy-Blick (#27): 48 % | Retouren: 92 % · Inflation: 92 % |
| Was kostet ein Kind? (#87, Preis-Raten): 50 % | |

TikTok-Spitzen: GTA-6-Release (407 Aufrufe), Sketch „Wir sind doch eine Familie“ (#91, 395), Milliarde-Karussell (395),
Azubi Rohrleitungsbauer vs. Friseur (#12, 355), Max & Tim Finale (#25, 348). Die meisten Kommentare holten Fragen nach
einer **eigenen Zahl**: „Wie schnell ist dein Internet?“ (7), „Wo lädst du?“ (#41, 5), „Schreib Jahr und Preis deines
Führerscheins“ (#86, 4).

**Was gewinnt:** Figuren und Geschichten, „du“ und deine Gewohnheiten, Mitraten, Release-Tage großer Trends.
**Was verliert:** abstrakte Fakten und Haushalts- bzw. Strom-Spartipps.

### Die Regeln

1. **Im ersten Bild eine Figur:** Die erste Szene zeigt Max, Tim, eine Sketch-Figur (`bild`) oder Dotchi
   (`"dotchi": "denkt"` bzw. `"staunt"` im `titel`). Keine reine Texttafel ohne Figur. Der erste gesprochene Satz
   hat höchstens 8 Wörter und spricht „dich“ an oder stellt die Frage.
2. **Mindestens 7 von 21 Videos mit Figuren** (`bild`-Szenen: Geschichten, Sketche, Max & Tim) – bisher waren es 4.
3. **Kommentar-Köder:** Am Ende nach einer **eigenen Zahl** fragen, die jeder kennt und gern zeigt (Internet-Speed,
   Preis des eigenen Führerscheins, Alter, Stadt, Baujahr des Autos) oder **A/B bzw. JA/NEIN** bei einem Dilemma.
   **Seit 04.12.2026 Pflicht für jeden neuen Eintrag: Feld `kommentar`** – der erste Kommentar des Kanals unter dem
   Post (der Wochenplan setzt ihn in Metricool). Darin **bezieht Dotchi klar Stellung und fordert Widerspruch heraus**,
   statt die Frage aus dem Video zu wiederholen, z. B. „Dotchi ist Team Tim 🎲 Wer hält zu Max? Schreib A 👇“ oder
   „9 € pro Stunde Handyzeit? Dotchi sagt nein 😏 Wer würde das Geld trotzdem nehmen? JA 👇“. Höchstens ~110 Zeichen,
   antwortbar mit einem Wort, frech aber nie gegen Personen oder Gruppen, keine neue Zahl, die nicht im Video steht.
   Grund: Bis 03.12. kamen auf 40 Videos fast keine Kommentare – ein leerer Kommentarbereich schreckt ab.
4. **Weiterschicken:** pro Woche mindestens 3 Videos, die man jemandem schickt – Sketche über Chef, Kollegen,
   Partner, Eltern oder Warnungen zum Weiterleiten („Schick das deiner Mama“).
5. **Kürzer:** 18–28 Sekunden, nie über 30 (siehe Tempo). Lieber eine Szene weniger.
6. **Raus:** Haushalts- und Strom-Spartipps (Spülen, Trockner, Standby, Kühlschrank …) und abstrakte Fakten ohne
   „du“ – höchstens eins pro Woche, und dann mit Figur im Hook.

### Feste Wochenformate

Die Woche läuft seit dem 07.12.2026 **von Montag bis Sonntag** (die Sonntags-Planung belegt die folgende Woche,
der Sonntag ist also nie leer). Feste Plätze machen den Kanal wiedererkennbar:

| Tag | Uhrzeit | Format | Aufbau |
|---|---|---|---|
| Montag | 20:30 | 💼 **Rate das Gehalt** | **seit 21.12.2026 zuerst eine `bild`-Szene mit Figur** (z. B. jemand im Beruf, der fragt oder angibt), `raten` erst als 2. Szene – Grund: über KW 50–51 wurde `raten` als erste Szene auf Instagram zu 57–64 % weggewischt (Bäcker 62,5 %, Nobelpreis 60,6 %, Skitag 57 %, Pilot 64,2 %), `bild` zuerst nur zu 42 % (n = 29). Dann `raten`: „Was verdient ein/e …?“ mit drei plausiblen Medianen (Entgeltatlas, Stand angeben), dann Einordnung (`vs` oder `zahl`), Kommentar-Frage „Was hattest du? A, B oder C?“ |
| Mittwoch | 20:30 | 🤔 **Würdest du …?** | Geld-Dilemma wie „10.000 € – aber 1 Jahr ohne Handy?“ (#131): Hook mit Dotchi, 2–3 Rechen-Szenen mit überraschender Wendung, Urteil, „Schreib JA oder NEIN“ |
| Freitag | 17:30 | 🔍 **Dotchi checkt: Mythos oder wahr?** | ein verbreiteter Geld- oder Alltags-Mythos, Urteil mit Stempel „MYTHOS“ oder „STIMMT“, Quelle im Fuß |
| Sonntag | 20:30 | 👬 **Max & Tim** – jede Woche eine neue Folge | 5–7 Szenen, davon mindestens 3 `bild` (Figuren wie in #23 und #132), eine Rechnung, Urteil, „Team Max oder Team Tim? A oder B“, Schluss: „Neue Folge nächsten Sonntag 👀“ |

Max & Tim zählt nicht als „Serie der Woche“ (die gibt es zusätzlich). Die festen Formate zählen bei den Quoten mit:
Rate das Gehalt = Gehalt und Preis-Raten, Max & Tim = Sketch, Mythos = Wow.

### Messen und nachsteuern

- **Jeden Montag** wertet die Cloud-Aufgabe „Dotchi Auswertung“ die Zahlen aus Metricool aus (TikTok: Aufrufe, Likes,
  Kommentare, Shares; Instagram: Wegwisch-Rate, Zuschauzeit) und trägt sie unter „Erkenntnisse aus den Zahlen“ ein.
  Die Freitags-Aufgabe richtet die neue Woche danach aus: mehr von dem, was gewinnt.
- **Ziele bis Ende Dezember 2026:** Wegwisch-Rate auf Instagram unter 55 % (heute rund 70 %) · jede Woche mindestens
  ein TikTok über 1.000 Aufrufe · jede Woche 3 Videos mit mindestens 5 Kommentaren.

## Phase 1: Start (die ersten 4 Wochen)

**Mischung pro Woche (21 Videos):**

| Bereich | Anteil | pro Woche | Beispiele |
|---|---|---|---|
| 💰 Geld im Alltag | 70 % | ~15 | Kaffee, Döner, Abos, Handyvertrag, Lieferdienst, Markenprodukte vs. Eigenmarke, Zigaretten-/Energy-Drink-Kosten, Fitnessstudio |
| 🚗 Mobilität & Wohnen (auch Geld) | in den 70 % enthalten | | Auto vs. Bahn vs. Rad, Deutschlandticket, Mieten vs. Kaufen, Heizen, Strom |
| ⏱️ Zeit | 10 % | ~2 | Bildschirmzeit, Pendeln, Warteschlangen, Schlaf |
| 🍔 Essen (mit Zahlen) | 10 % | ~2 | Selbst kochen vs. bestellen, Fast Food vs. Meal Prep |
| ⚡ Strom & Technik | 10 % | ~2 | Standby, Wasserkocher vs. Herd, Handy-Laden, Gaming-PC |

**Tagesablauf** (Faustregel, kein Muss):

| Uhrzeit | Was | Warum |
|---|---|---|
| 12:30 | leichter Geld-Klassiker (Kaffee, Snacks, Abos) | Mittagspause: schnell verständlich |
| 17:30 | Abwechslung (Zeit, Essen, Strom/Technik) oder Mobilität | Feierabend, Heimweg |
| 20:30 | stärkster Vergleich des Tages – große Zahlen, polarisierend (Mieten vs. Kaufen, Auto vs. Bahn) | Hauptzeit, meiste Kommentare |

**Formate mischen** (gegen Wiederholung, wichtig für YouTube): ca. 60 % „A vs. B“ (Kaffee-Muster),
25 % „Was kostet dich X im Jahr?“ (Döner-Muster mit Pointe), 15 % „Damals vs. heute“ oder „In Perspektive“
(„So lange arbeitest du dafür“). Gleiche Themen nie zwei Tage hintereinander.

## 📊 Erkenntnisse aus den Zahlen (bei jeder Auswertung oben ergänzen)

- **Stand 28.12.2026** (KW 52, 21.–27.12.: 21 TikToks, 21 Reels, 19 davon mit Figur im ersten Bild): **Wegwisch-Ziel wieder
  erreicht und bester Wert bisher, die anderen beiden nicht** – Instagram-Wegwisch-Median **39,5 %** (Ziel < 55 % ✅; KW 51 42 %,
  4 Wochen davor 59 %), 19 von 21 Reels unter 55 %, Ø Zuschauzeit 7,8 s; TikTok-Median **702 Aufrufe** (KW 51 zum gleichen Zeitpunkt
  713, 4 Wochen davor 352), Spitze 772 (Ziel 1.000 ❌); 1 Video mit ≥ 5 Kommentaren (Ziel 3 ❌); TikTok gesamt 26 Kommentare,
  0 Shares, 157 Likes.
  - Gewinner: Heiligabend frei? (#175, 744, **10 Kommentare, 26 Likes, 30,1 %** – in allem vorn), Kürzester Tag (#169, 772, auf
    Instagram 392 Aufrufe), Mythos Handy-Akku (#182, 632 – die anderen beiden vom selben Tag nur 291 und 294), Opa spendet (#187, 489
    nach einem Tag, 16 Likes), Ost/West-Gehalt (#174, 35,5 %). Verlierer: Rate das Gehalt Apothekerin (#171, 59,6 %), Raten Weihnachtsumsatz
    (#172, 56,9 %), Handyzeit nach Alter (#184, 54,5 % und 304 – einzige `titel`-Tafel), Geschenkpapier (#181, 291, 0 Likes).
    Gutschein (#188, 277) und Max & Tim Silvester (#189, 284) liefen erst Sonntag – nächste Woche neu bewerten.
  - Hinweise (kleine Zahlen, kein Beleg): Von Mo bis Do lagen alle 12 TikToks bei 700–772, egal welches Thema – Aufrufe trennen dort kaum,
    Likes, Kommentare und Wegwisch-Rate sagen mehr. Seit dem 25.12. meist nur rund 300 (Feiertage oder noch zu jung). Test „Figur
    zuerst, `raten` als 2. Szene“: half bei #171 kaum (59,6 % gegen 62,5 % und 64,2 % mit `raten` zuerst, n = 1) – nächste Woche
    folgen #192, #193, #208. Über 2 Wochen `bild` zuerst 38,5 % (n = 35), `titel` 54,5 % (n = 3), `raten` 57 % (n = 4).
    Auf Instagram steht fast überall genau 1 Kommentar, vermutlich der eigene erste – echte kommen dort kaum.
  - Folgerung (ab 04.01., KW 53 ist schon geplant): **mehr** „Gilt das für dich?“-Sketche über Rechte und Irrtümer im Job (Muster #175:
    frei, Urlaub, Zuschlag) und Mythos-Checks mit Familienfigur (Muster #182), davon je 2–3 pro Woche; **weniger** `raten`: höchstens
    2 pro Woche, bis der Test ausgewertet ist, und keine `titel`-Tafel als erste Szene.

- **Stand 21.12.2026** (KW 51, 14.–20.12.: 21 TikToks, 21 Reels, 18 davon mit Figur im ersten Bild): **Wegwisch-Ziel klar
  erreicht, die anderen beiden nicht** – Instagram-Wegwisch-Median **42 %** (Ziel < 55 % ✅; KW 50 50,5 %, 4 Wochen davor 65,8 %),
  18 von 21 Reels unter 55 %, Ø Zuschauzeit 8,7 s; TikTok-Median **713 Aufrufe** (KW 50 662, davor 283,5), Spitze 834 (Ziel 1.000 ❌ –
  aber KW 50 hat es nachträglich geschafft: Max & Tim #153 1.288, Bargeld #152 1.281, Winterjacke #151 1.077); 0 Videos mit
  ≥ 5 Kommentaren (Ziel 3 ❌), TikTok gesamt nur 11 Kommentare, 1 Share, 177 Likes.
  - Gewinner: Weihnachts-Verhör Opa/Pflege (#163, 834, 19 Likes) und Tante/Hebamme (#165, 817), Kino Avengers/Dune (#161, 813;
    Instagram 533 Aufrufe), Weiße Weihnachten (#164, 790), Rentiere (#167, 785, 32,9 %), Paket-Abgabetag (#137, 30,4 %);
    auf Instagram Max & Tim Heiligabend (#168, 1.211 Aufrufe) und Brückentage 2027 (#134, 1.155). Verlierer: Würdest du Lieferdienst
    (#159, 233), Dotchi Wrapped (#138, 234 und 68,6 % – einzige `titel`-Tafel), Skitag-Raten (#140, 236 und 57 %),
    Rate das Gehalt Pilot (#155, 64,2 %).
  - Hinweise (kleine Zahlen, kein Beleg): Alle 6 TikToks von Di 12:30 bis Do 12:30 blieben bei 230–300, egal welches Format –
    eher ein Konto-Tief als der Inhalt. Über 2 Wochen: `bild` zuerst 42 % weggewischt (n = 29), `titel` 54 %, `raten` 61,5 % (n = 4,
    alle über 55 %). Videos brauchen bis zu einer Woche bis 1.000 Aufrufe. Kommentare kamen nur bei „Schreib deinen Betrag“ (KW 50).
  - Folgerung: **mehr** Familien-/Weihnachts-Sketche mit Figur im ersten Bild („Opa sagt …“, „Tante fragt …“) und Mythos-Checks
    zu Tagesanlässen; **weniger** `raten`/`titel` als erste Szene (auch #172, #178 nächste Woche) und JA/NEIN-Fragen – jede Woche
    mindestens 5 Videos mit „Schreib deinen Betrag / deine Zahl“ als Kommentar-Frage.

- **Stand 14.12.2026** (KW 50, 07.–13.12.: 15 TikToks, 15 Reels – Mo/Di lief nichts, erste Woche mit Stimmen und
  Phase 3): **bisher beste Woche, erstes Ziel erreicht** – Instagram-Wegwisch-Median **50,5 %** (Ziel < 55 % ✅; KW 49
  67 %, 4 Wochen davor 72,4 %), 12 von 15 Reels unter 55 %, Ø Zuschauzeit 7,5 s statt 4,6 s; TikTok-Median **495 Aufrufe**
  (KW 49 349, 4 Wochen davor 260,5), Spitze 896 (Ziel 1.000 ❌); 1 Video mit ≥ 5 Kommentaren (Ziel 3 ❌); TikTok gesamt
  15 Kommentare, 3 Shares, 145 Likes.
  - Gewinner: Brief an den Weihnachtsmann (#148, 896 Aufrufe, 27 Likes, 41,5 %), Game Awards (#142, 871, 2 Shares, 43,7 %),
    Wie alt ist dein Auto? (#145, 798, 45 %), Nobelpreis-Raten (#144, 782), Winterjacke (#151, 636 und 38,5 %, auf Instagram
    679 Aufrufe – 5-mal so viel wie sonst), Bargeld im Portemonnaie (#152, 6 Kommentare: „Schreib deinen Betrag“).
    Verlierer: Max & Tim Last-Minute-Geschenke (#153, 185 – erst Sonntagabend, nächste Woche neu bewerten), Weihnachtsarbeit
    Teil 2 (#150, 317, 0 Likes), Weihnachtsmann buchen (#133, 322), Mythos Gehaltserhöhung (#146, 330), Laden vs. Lager
    (#149, 339 und 58 %), Rate das Gehalt Bäcker (#135, 62,5 % – höchste Wegwisch-Rate der Woche).
  - Hinweise (kleine Zahlen, kein Beleg): Über 2 Wochen wird `bild` als erste Szene am seltensten weggewischt (48,5 %,
    n = 14) vor `raten` (62,5 %, n = 5) und `titel` (67 %, n = 17) – die Figur im ersten Bild wirkt. Auf TikTok liefen
    diese Woche die 12:30-Videos am besten (Median 798 gegen 370 und 430), in KW 49 noch nicht (328/349/366).
    Kommentare kommen bei „Schreib deine Zahl“ (Bargeld-Betrag), kaum bei JA/NEIN oder A/B.
  - Folgerung: **mehr** Figuren-Hook + Alltagsfrage mit „du“ zu einem Tagesanlass (Weihnachtspost, Game Awards, Auto,
    Winterjacke) und Kommentarfragen nach einer eigenen Zahl („Schreib deinen Betrag/dein Baujahr“); **weniger** reine
    Gehaltsvergleiche zweier Berufe (Laden vs. Lager, Teil 2-Fortsetzungen) und `raten` mit Gehaltszahlen als Einstieg –
    Rate das Gehalt nächste Woche testweise mit Figur im ersten Bild, das Raten erst in Szene 2.

- **Stand 07.12.2026** (KW 49, 30.11.–06.12.: 21 TikToks, 21 Reels, erste volle Phase-2-Woche): **deutlich besser, Ziele
  noch verfehlt** – TikTok-Median 347 Aufrufe (4 Wochen davor 253, +37 %), Spitze 649 (Ziel 1.000); Instagram-Wegwisch-Median
  67,3 % (davor 73,1 %, Ziel < 55 %), 5 Reels unter 55 %; 0 Videos mit ≥ 5 Kommentaren (TikTok 8 Kommentare, 3 Shares).
  - Gewinner: Verdient nach Alter (#120, 649 Aufrufe, 26 Likes), Deutschlandticket Teil 2 (#121, 504), Umtausch „Darauf hast
    du kein Recht“ (#122, 499 und 46 % weggewischt), ICE-Raten (#117, 460), Weihnachtskarte (#125, 48 %), Adventskalender-Raten
    (#112, 48 %), Erstes Smartphone (#123, 50 %). Verlierer: Winterreifen (#129, 91 % weggewischt), Deutschlandticket Teil 1
    (#118, 80 %), Bar oder Karte (#113, 76,5 %), Gehalt AT vs. DE (#127, 253 Aufrufe); Max & Tim (#132, 123) und „Würdest du“
    (#131, 217) liefen erst Sonntag und hatten weniger als einen Tag – nächste Woche neu bewerten.
  - Hinweise (kleine Zahlen, kein Beleg): Über 2 Wochen liegen `raten` (65 %, n = 5) und `bild` (68 %, n = 7) beim Wegwischen
    vor `titel` mit Dotchi (73 %, n = 30), auf TikTok alle gleich (~270–290). Am besten hielten Titel mit **„du“ und einem
    Irrtum oder einer eigenen Erinnerung** („Darauf hast du kein Recht“, „Wie alt warst du …?“), am schlechtesten trockene
    Zahl-Titel (Ticketpreis-Verlauf, Bargeldquote, Reifen-Gesetz).
  - Folgerung: **mehr** „Du irrst dich“-Hooks (passt zum Mythos-Check am Freitag), „deine eigene Zahl“ (Alter, erstes Handy,
    Verdienst) und Preis-Raten; **weniger** Preis-Verläufe und Statistik-Titel ohne „du“. Kommentare bleiben das schwächste
    Ziel: Fragen mit einer Zahl, die jeder hat („Schreib dein Alter“), statt JA/NEIN.

- **Stand 04.12.2026** (KW 48, 23.–29.11.: 20 TikToks, 19 Reels; YouTube seit 04.12. aus): **alle Ziele verfehlt** –
  TikTok-Median 234 Aufrufe (4 Wochen davor 258), Spitze 402 (Ziel 1.000); Instagram-Wegwisch-Median 76,5 % (davor 71 %,
  Ziel < 55 %), kein Reel unter 55 %; 0 Videos mit ≥ 5 Kommentaren (insgesamt 4 Kommentare, 1 Share).
  - Gewinner: Sketch „Wir sind doch eine Familie“ (#91, 402 Aufrufe), Preis-Raten Weihnachtsbaum (#108, 59 % weggewischt)
    und Top 1 % (#96, 65 %). Verlierer: Texttafel-Fakten – Datenschutzerklärungen (#105, 84 Aufrufe), Arzt vs. Zahnarzt
    (#98, 164), Black-Friday-Serie Teil 3 (#109, 88 % weggewischt), Black-Friday-Umsatz (#103, 80,5 %).
  - Hook-Arten über beide Wochen (nur Hinweis, kleine Zahlen): `raten` als erste Szene 62 % weggewischt (n = 4),
    `bild` 70 % (n = 7), `titel` mit Dotchi 75 % (n = 20) – Dotchi auf der Titeltafel zieht kaum besser als eine Texttafel.
  - Laufende Woche 30.11.–03.12. (erste Phase-2-Woche, alle ≤ 28 s, Hinweis): TikTok-Median 340 (+45 %), Wegwischen
    66 %; Spitzen „Wie viel hast du schon verdient? Nach Alter“ (#120, 649 Aufrufe, 25 Likes) und ICE-Raten (#117, 459);
    Adventskalender-Raten (#112) 48 % und Erstes Smartphone (#123) 50 % – erstmals Reels unter 55 %. Kommentare weiter ≈ 0.
  - Folgerung: **mehr** `raten`-Einstiege, „deine eigene Zahl“-Themen (Gehalt/Verdienst nach Alter) und Sketche über
    Chef und Gehalt; **weniger** reine Titeltafel-Fakten (Black-Friday-Statistik, Datenschutz, Strom) – wenn `titel`,
    dann als Frage an „dich“ in höchstens 8 Wörtern.

- **Stand 29.11.2026** (105 TikToks, ~100 Reels): Die erste Sekunde entscheidet – im Schnitt wischen auf Instagram
  rund 70 % in den ersten 3 Sekunden weg, Figuren und Geschichten am wenigsten (40–50 %), Haushalts- und
  Strom-Tipps am meisten (über 90 %). Details und Regeln: „🚀 Phase 2“ oben.

Ältere Stände (TikTok, 8.11.2026):


- **Alle Videos bleiben bei ca. 250 Aufrufen hängen** (Median 260, 35 Videos ab 28.10.): TikTok zeigt sie der ersten
  Testgruppe, schiebt aber keins weiter. Ziel ist, dass mehr Leute **bis zum Ende schauen und reagieren**.
- **Die meisten Likes** (3–5 % statt 1,7 %) holten **Geschichten und riesige Zahlen**: Max vs. Tim, „1 Milliarde =
  20.766 Jahre“, „Weltreise günstiger als München“, „1 € pro Handy-Blick“. → Pro Woche mindestens 4 Videos mit
  gezeichneter Geschichte (`bild`) oder einer „Wie-bitte?!“-Größenordnung.
- **Gehalt** liegt leicht über dem Schnitt (278 statt 236 Aufrufe) – Schwerpunkt bleibt. *(Nachgerechnet am 22.11.:
  fair verglichen 277 gegen 258,5 Aufrufe, p = 0,15 – also nur ein Hinweis, kein Beleg. Das Thema allein hebt
  Dotchi nicht über die ~250 Aufrufe; entscheidend sind Einstieg, Dranbleiben und Weiterschicken.)*
- **Kommentare fast null** (15 bei 44 Videos): Offene Fragen („Was verdienst du?“) beantwortet keiner. → Die letzte
  Szene fragt **A oder B** mit Emoji, z. B. „🅰️ Team Max oder 🅱️ Team Tim? Schreib A oder B“ – ein Zeichen reicht.
- **Lotto-Video: 2 Aufrufe** – Glücksspiel wird eingeschränkt. → Keine Videos zu Lotto, Wetten, Casino, Krypto-Kurs.
- **Uhrzeit und Länge** machen bisher keinen Unterschied (12:30/17:30/20:30 und ≤30 s/>30 s alle ähnlich).

## Qualität: Videos, die wir selbst schauen wollen

Jedes Video muss mindestens eins davon liefern – sonst wird es nicht gemacht:

- **Überraschende Zahl:** Am Ende weiß man etwas, das man vorher falsch geschätzt hätte („780 € im Jahr für Döner?!“).
- **Mehrwert:** ein Tipp oder eine Erkenntnis, die man direkt nutzen kann (Spartipp, bessere Wahl, Rechentrick).
- **Gesprächsstoff:** Man will es jemandem zeigen, markieren oder widersprechen.

**Nicht mehr:** Vergleiche, deren Ergebnis jeder schon kennt, ohne neue Zahl („Wasser ist billiger als Cola“),
reine Aufzählungen ohne Urteil, Themen, die wir schon hatten – auch nicht mit leicht anderem Titel.
Jeder Vergleich hat ein `konzept` (Thema + Blickwinkel, z. B. `doener-jahreskosten` vs. `doener-preis-damals-heute`);
`python3 generate.py --doppelte` meldet gleiche Konzepte und fast gleiche Titel.

## ⏱ Tempo: höchstens 30 Sekunden (seit 29.11.2026)

Kurze Videos werden öfter zu Ende geschaut. Mit der alten Stimme dauerte ein Video rund 30 Sekunden, mit der neuen
(ruhigeren) Stimme dieselben Texte 42 bis 53 Sekunden. Gemessen an 31 Sätzen: Die Stimme schafft etwa
13 **gesprochene** Buchstaben pro Sekunde plus 0,6 s Pause je Satzteil – und ausgesprochene Zahlen sind lang:
„6575 Euro“ sind 41 Buchstaben, „gut 6500 Euro“ nur 30.

- **Ziel: 18 bis 28 Sekunden, nie über 30** (`video.max_sekunden` in `config.json`, seit 29.11.2026; vorher 25–38).
- **Seit 29.11.2026 strafft der Generator die Stimme** (Wunsch des Nutzers: „einige Videos sind vom Sprachtempo her
  etwas langsam“): Sätze unter 16 gesprochenen Buchstaben pro Sekunde werden schneller (höchstens +25 %, die
  Tonhöhe bleibt), Stille am Satzrand fällt weg, zwischen den Sätzen bleiben 0,4 s Luft (`stimme.straffen`,
  `video.pause_nach_satz`). Die Videos werden dadurch rund 15 % kürzer, `--vorschau` rechnet das mit ein.
- 5 bis 7 Szenen, pro Szene **ein** kurzer Satz (höchstens ~60 Zeichen).
- Im Sprechtext Zahlen **runden** und sparsam einsetzen (höchstens zwei pro Szene) – die genaue Zahl steht im Bild.
- Quellen und Nebensätze gehören in den Fuß oder ins Bild, nicht in die Stimme.
- `python3 generate.py --vorschau` zeigt die geschätzte Länge mit der echten Sprechgeschwindigkeit und warnt mit ⚠,
  samt den längsten Sätzen. Die Stimme läuft außerdem 15 % schneller (`stimme.einstellungen.speed` = 1,15).

## 🎯 Hook-Regeln: die ersten 2 Sekunden entscheiden

Die meisten wischen in der ersten Sekunde weiter. Die erste Szene ist außerdem das Vorschaubild im Profil.
- **Seit 29.11.2026: im ersten Bild eine Figur** (Max, Tim, Sketch-Figur in `bild` oder Dotchi im `titel`).
  Reine Texttafeln wurden auf Instagram zu 90 % und mehr weggewischt, Geschichten nur zu 40–50 %.
- **Höchstens 8 Wörter**, groß, sofort lesbar – eine **Zahl**, eine **Frage an „dich“** oder ein **Widerspruch**.
  Gut: „Wie lange arbeitest du für *1 Milliarde €*?“, „*4.013 €* – verdienst du mehr?“, „Popcorn bezahlt das *Kino*“.
  Schlecht: „Heute vergleichen wir …“, „Kaffee to go vs. Zuhause“ (kein Reiz, keine Zahl).
- Der **erste gesprochene Satz** wiederholt nicht den Titel, sondern stellt die Frage, die man beantwortet haben will.
- Die Auflösung kommt **nicht** in den ersten 3 Sekunden – Spannung bis zur Zahl.
- Eine gezeichnete Figur mit Sprechblase (Szene `bild`) als erste Szene fällt im Feed besonders auf – gern 2–3× pro Woche.

## 🙊 Keine Spoiler (seit 22.11.2026)

Bis 28.11. verriet die Caption in 18 von 18 Videos das Ergebnis, oft in den ersten 60 Zeichen („Auflösung: 219.110 €“
beim Preis-Raten). Wer die Pointe schon liest, schaut nicht zu Ende und rät nicht mit.
- **Die Caption ist die Frage, nicht die Antwort.** Erste Zeile = die Frage in Wörtern, die man sucht
  („Was verdient ein Zahnarzt?“, „Führerschein: was kostet er 2026?“). **Keine Ergebniszahl, kein „Auflösung:“.**
  Die Quelle darf ans Ende („Quelle: Destatis“), aber ohne die Zahl der Pointe.
- **Der Quellenfuß erscheint erst am Ende** (ab der Urteil-Szene, sonst in der letzten Szene; beim Preis-Raten
  frühestens nach der Auflösung). Mit `"fuss_ab": N` lässt sich das je Video festlegen.
- `python3 generate.py --vorschau` warnt mit „⚠ Spoiler“, wenn die Caption eine Zahl nennt, die erst das Video zeigt.
  Jede Warnung beheben.

## 💼 Gehalt & Geld: unser stärkstes Thema (mindestens 7 von 21 pro Woche)

Gehälter gehen am meisten viral: Jeder vergleicht sich, jeder hat eine Meinung, jeder will wissen, ob er „gut“ verdient.
Darum jede Woche **mindestens 7 Gehalts- bzw. Geld-Videos**, davon **mindestens 4 echte Gehaltsvergleiche**, davon eins täglich um 20:30
möglich. Formate:

| Format | Beispiele |
|---|---|
| ⚔️ Gehalts-Battle | Pflege vs. Polizei, Erzieherin vs. Informatiker, Busfahrer vs. Lokführer, Friseur vs. Kfz-Mechatroniker |
| 📊 „Was verdient Deutschland wirklich?“ | Median vs. Durchschnitt (die meisten verdienen weniger als der Durchschnitt), Gehalt mit 25 vs. 45, Bundesland gegen Bundesland |
| 🏆 „Ab wann gehörst du zu den oberen 10 %?“ | Einkommensgrenzen für obere 50/10/1 % (z. B. IW-Einkommensrechner, Destatis) |
| 💶 Brutto vs. Netto | „Von 4.000 € brutto bleiben dir …“ (Beispielrechnung, Steuerklasse I, ohne Wertung) |
| ⏱️ Gehalt pro Minute | „So viel verdienst du pro Minute – und so lange arbeitest du für …“ |
| 🌍 DACH-Gehälter | gleicher Job in Deutschland, Österreich und der Schweiz, nach Miete gerechnet |
| 🎓 Azubi-Gehälter | Top und Flop der Ausbildungsvergütungen (BIBB) |

Regeln: immer **Median brutto, Vollzeit**, mit Quelle und Stand (Entgeltatlas der BA, Destatis Verdiensterhebung, BIBB,
Lohnspiegel/WSI, IW). **Keine Einzelpersonen, kein Berufs-Bashing, keine Politik** (kein Bürgergeld, keine Steuer- oder
Gender-Pay-Gap-Debatte). Stempel passend: „VERDIENT MEHR“. Kommentar-Frage zum Mitmachen: „Was verdienst du in deinem Job?“,
„Welchen Beruf sollen wir als Nächstes vergleichen?“ – die Antworten liefern neue Ideen.

## Wow-Faktor: Neues statt Alltags-Spartipps (mindestens 5 von 21 pro Woche)

Die Spar-Klassiker (Kaffee, Abos, Döner, Standby …) haben wir. Jede Woche brauchen wir **mindestens 5 Vergleiche mit einem
Fakt, den die meisten noch nicht kennen** – Typ „Wusstest du?“, belegt mit Quelle. Beispiele: Kino-Popcorn bezahlt das Kino,
eine Tasse Kaffee verbraucht mehr Wasser als zwei Duschen, eine KI-Frage braucht weniger Strom als 9 Sekunden Fernsehen.
Gute Quellen: Studien von Unis und Instituten, Statistikämter, Verbraucherzentralen, Geschäftsberichte, technische Berichte
von Firmen. **Höchstens 4 klassische Spar-Videos pro Woche.**

## Trends: mit der Zeit gehen (mindestens 5 von 21 pro Woche)

Was gerade passiert, bringt Abwechslung und Reichweite. Vor jeder Woche `TRENDS.md` lesen und per Websuche
prüfen, was in der Zielwoche ansteht oder gerade alle bespricht: neue Handys und Konsolen, große Game- und
Kino-Releases, Preiserhöhungen, Shopping-Tage, Feiertage, Wetter. Neue Trends in `TRENDS.md` eintragen.

- **Timing:** Trend-Videos in die Woche *vor* bzw. *um* den Anlass legen, das stärkste auf den Tag selbst um 20:30.
- **Mindestens 5 Trend-Videos pro Woche**, der Rest nach der Mischung oben. Trends zählen zur Geld-Quote, wenn es um Preise geht.
- **Echte Zahlen** (Preise, Termine) immer mit Quelle und Stand im `fuss` – bei Trends ändern sich Zahlen schnell.

## Serien (1 Serie pro Woche, 2–4 Teile)

Serien bringen Follower: Wer Teil 1 sieht, folgt, um Teil 2 nicht zu verpassen. Pro Woche **eine** Serie mit
2–4 Teilen, an **aufeinanderfolgenden Tagen um 20:30** (in vergleiche.json einfach an die passenden Stellen legen –
die Reihenfolge dort ist die Posting-Reihenfolge).

- Titel und Hook mit Teil-Nummer: `"titel": "Lebenskosten Teil 1/3: Kaffee"`, erste Szene z. B. `["*TEIL 1/3*", 60]`.
- Letzte Szene: Cliffhanger statt nur Frage – „Teil 2 morgen: das Handy. Folgen, sonst verpasst du's 👀“.
- Caption beginnt mit „Teil 1/3 –“. Jeder Teil hat ein eigenes `konzept` (z. B. `lebenskosten-kaffee`).

| Serie | Teile (Beispiele) |
|---|---|
| 💸 **Was dich ein Leben lang kostet** | Kaffee, Handy, Auto, Streaming – jeweils „ab 18 bis 67“ hochgerechnet (Beispielrechnung) |
| 🏙️ **Städte-Turnier** | München vs. Leipzig ✅ → Sieger gegen Hamburg → gegen Berlin … Kommentar-Frage: „Welche Stadt als Nächstes?“ |
| 💼 **Gehaltscheck** | Pflege ✅, Handwerk, Büro, Lehramt – immer Median brutto mit Quelle |
| 📆 **Damals vs. heute** | Döner ✅, Kino ✅, dann Benzin, Pizza, Miete – mit Jahr und Quelle |
| 🎯 **30-Tage-Spar-Challenge** | Woche 1–4: was ein kleiner Verzicht pro Woche bringt |

## 🪙 Dotchi-Formate: mitraten, mitlachen, wiedererkennen (mindestens 6 von 21 pro Woche)

Seit dem 16.11.2026 hat der Kanal ein Gesicht: **Dotchi, die Münze**. Sie macht die Videos wiedererkennbar und
gibt ihnen Humor. Dazu kommen drei Formate, bei denen die Zuschauer **mitmachen** statt nur zuschauen
(Wunsch des Nutzers: „kreativer werden“). Die Formate dürfen sich mit Gehalt, Wow und Trends überschneiden.

**Dotchi in jedem Video:** Das Urteil (`urteil`) und die Kommentar-Frage am Ende zeigen das Maskottchen von selbst.
Zusätzlich in **1–2 Szenen pro Video** reagieren lassen: `"dotchi": "denkt"` im Hook, `"dotchi": "staunt"` bei der
größten Zahl, `"dotchi": "genervt"` bei Abzocke. Nicht in jeder Szene – sonst nutzt es sich ab.

| Format | pro Woche | Aufbau | Beispiele |
|---|---|---|---|
| 🎯 **Preis-Raten** | 2–3 | 1. `raten` als erste Szene (Frage, Emoji, A/B/C, 3 Sekunden) → 2. `zahl` mit der Auflösung und `"dotchi": "staunt"` → 3. Einordnung (`vs`, `reihen` oder `zahl`: „so lange arbeitest du dafür“, „pro Tag“) → 4. Kommentar-Frage: „Was hattest du? A, B oder C?“ bzw. eine eigene Erfahrung („Was hat deiner gekostet?“) | Führerschein ✅ (#86), Kind bis 18 ✅ (#87), GTA-5-Umsatz ✅ (#88), dann: ein ICE, eine Minute Fernsehwerbung, ein Weihnachtsbaum, ein Kilo Safran, ein Ticket für die ISS |
| ⏳ **Seit deiner Geburt / nach Alter** | 1 | Hook (`titel`) → `reihen` mit Altersstufen (mit 18 / 25 / 30 / 40 / 50), `unten`: „Wie alt bist *du*?“ → eine absurde Hochrechnung (`zahl`) → Kommentar-Frage: „Wie alt bist du – und wie viel wäre es?“ | 1 € pro Tag ✅ (#89), dann: so viele Tage hast du gelebt, so lange hast du geschlafen, so viel hast du schon verdient (Median), so viele Stunden am Handy |
| 🎭 **Sketch mit Dotchi** | 2 | 1–2 `bild`-Szenen mit Sprechblasen (`sagt`) – eine Alltagssituation, die jeder kennt; Dotchi tritt als Figur auf (`"wer": "dotchi"`) und sagt den trockenen Spruch → 2–3 Szenen mit der echten Rechnung → `urteil` → Kommentar-Frage als A/B oder JA/NEIN | Meeting statt Mail ✅ (#90), „Wir sind doch eine Familie“ ✅ (#91), dann: „Ich zahl später“ (Ratenkauf), der Kollege mit dem Lieferdienst, „Nur kurz zu IKEA“, Abo-Falle im Fitnessstudio im Januar |
| 🏆 **Rangliste** | 0–1 | `reihen` mit `"umgekehrt": true` (Platz 5 zuerst, Platz 1 zuletzt) und `hervor` für Platz 1 | die 5 teuersten Städte für Miete, die 5 bestbezahlten Ausbildungen – nur mit Quelle |

Regeln:
- **Preis-Raten:** Die drei Antworten müssen alle plausibel sein (Faktor 2–3 Abstand), die richtige steht **nicht immer
  an derselben Stelle** (A, B und C abwechseln). Echte Preise nur mit Quelle und Stand im `fuss`. Der gesprochene Satz
  der `raten`-Szene endet mit „Du hast drei Sekunden.“ Kein `urteil` nötig – der Stempel auf der richtigen Antwort ist das Urteil.
- **Sketche:** erfundene Personen (im `fuss` vermerken), niemand wird vorgeführt – der Witz liegt in der Situation,
  die Pointe ist immer eine **echte Rechnung**. Sprechblasen kurz halten (höchstens ~35 Zeichen, eine Blase pro Figur
  und Szene). Die Stimme erzählt: „Dein Chef sagt: …“.
- **Altersstufen:** runde, nachvollziehbare Rechnung; die Annahme (z. B. 365,25 Tage pro Jahr) steht im `fuss`.
- Die Kommentar-Frage muss mit **einem Wort** zu beantworten sein: A/B/C, JA/NEIN, das eigene Alter, ein Preis.

## Viral-Formate (bevorzugen – mindestens 7 von 21 pro Woche)

Ziel: Themen, die **jeder auf sich bezieht** und zu denen **jeder eine Meinung hat**.

| Format | Beispiele | Daten |
|---|---|---|
| 💼 Gehalts-Duelle | „Pflegekraft vs. Polizist – wer verdient mehr?“, „Azubi Bank vs. Azubi Handwerk“, „Lehrer vs. Ingenieur“ | Entgeltatlas der Bundesagentur für Arbeit (Median brutto, Stand angeben), Tarifverträge |
| 🏙️ Städte-Duelle | „Miete München vs. Leipzig“, „Döner Berlin vs. Hamburg“, „Deutschlandticket vs. Monatskarte früher in Stadt X“ | Mietspiegel/Statistik mit Quelle, sonst Beispielrechnung |
| 📆 Damals vs. heute | „Döner 2005 vs. heute“, „Kino, Benzin, Miete: 2000 vs. 2026“ | Destatis/Verbraucherpreise, seriöse Quellen – Jahr und Quelle in den Fuß |
| 🌍 Deutschland vs. Ausland | „Gehalt Deutschland vs. Schweiz“, „Benzin Deutschland vs. Polen“, „Döner Berlin vs. Istanbul“ | offizielle Statistiken, Wechselkurs mit Datum |
| ⏱️ Arbeitszeit-Rechner | „So lange arbeitest du mit Mindestlohn für ein iPhone / eine PS5 / eine Monatsmiete“ | Mindestlohn (aktueller Stand mit Quelle), Preise als Beispiel |

Regeln dafür: Gehälter immer als **Median brutto** mit Quelle und Stand, keine Einzelpersonen, kein Berufs-Bashing.
In der Urteils-Szene den Stempel anpassen: `"stempel": "VERDIENT MEHR"`, `"GÜNSTIGER"`, `"TEURER"` statt „BESSERE WAHL“. Nichts Politisches (Bürgergeld, Steuern-Debatten, Parteien).
Kommentar-Frage passend zum Identitäts-Thema: „Was verdienst du in deinem Job?“, „Aus welcher Stadt kommst du?“,
„Was hat dein erster Döner gekostet?“.

## Saison & Anlässe

| Zeitraum | Themen |
|---|---|
| November | Heizkosten (Heizung vs. Heizlüfter vs. Pulli 😏), **Black Friday (27.11.)**: „Rabatt oder Falle?“, Adventskalender |
| Dezember | Weihnachtsgeschenke-Budget, Glühwein auf dem Markt vs. selbst gemacht, Silvester-Feuerwerk vs. Party, Jahresrückblick „Dotchi Wrapped: dein Jahr in Geld“, Warnung: Gutscheine von 2023 verfallen am 31.12. |
| Januar | Vorsätze: Fitnessstudio vs. zu Hause (Preis pro Besuch, wenn man im Februar aufhört), Sparen vs. Konsum, „Dry January“ – was Verzicht spart, „Was ändert sich 2027 bei deinem Geld?“ (Mindestlohn 14,60 €) |
| Frühling | Fahrrad statt Auto, Grillen: Fertig vs. selbst gemacht, Urlaubsplanung früh vs. last minute |
| Sommer | Klimaanlage vs. Ventilator, Freibad vs. Baggersee, Urlaub: Flug vs. Zug |
| Herbst | Herbstmode, Halloween-Kostüm kaufen vs. selbst gemacht, Heizperiode |

## Phase 2: nach 4 Wochen

Am 29.11.2026 ausgewertet – siehe „🚀 Phase 2“ oben. Seitdem wertet die Montags-Aufgabe jede Woche aus.
