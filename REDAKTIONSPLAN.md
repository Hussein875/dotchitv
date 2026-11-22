# Redaktionsplan – welches Thema wann

Leitlinie für die Freitags-Aufgabe (und für dich). **3 Videos pro Tag** (12:30, 17:30, 20:30 Uhr) = **21 pro Woche**.
Geld und Zahlen ziehen am meisten – deshalb liegt der Schwerpunkt dort.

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

## 📊 Erkenntnisse aus den Zahlen (TikTok, Stand 8.11.2026 – bei jeder Auswertung aktualisieren)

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

## ⏱ Tempo: höchstens 40 Sekunden (seit 16.11.2026)

Kurze Videos werden öfter zu Ende geschaut. Mit der alten Stimme dauerte ein Video rund 30 Sekunden, mit der neuen
(ruhigeren) Stimme dieselben Texte 42 bis 53 Sekunden. Gemessen an 31 Sätzen: Die Stimme schafft etwa
13 **gesprochene** Buchstaben pro Sekunde plus 0,6 s Pause je Satzteil – und ausgesprochene Zahlen sind lang:
„6575 Euro“ sind 41 Buchstaben, „gut 6500 Euro“ nur 30.

- **Ziel: 25 bis 38 Sekunden, nie über 40** (`video.max_sekunden` in `config.json`).
- 5 bis 7 Szenen, pro Szene **ein** kurzer Satz (höchstens ~60 Zeichen).
- Im Sprechtext Zahlen **runden** und sparsam einsetzen (höchstens zwei pro Szene) – die genaue Zahl steht im Bild.
- Quellen und Nebensätze gehören in den Fuß oder ins Bild, nicht in die Stimme.
- `python3 generate.py --vorschau` zeigt die geschätzte Länge mit der echten Sprechgeschwindigkeit und warnt mit ⚠,
  samt den längsten Sätzen. Die Stimme läuft außerdem 15 % schneller (`stimme.einstellungen.speed` = 1,15).

## 🎯 Hook-Regeln: die ersten 2 Sekunden entscheiden

Die meisten wischen in der ersten Sekunde weiter. Die erste Szene ist außerdem das Vorschaubild im Profil.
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
| 🎯 **Preis-Raten** | 2–3 | 1. `raten` als erste Szene (Frage, Emoji, A/B/C, 5 Sekunden) → 2. `zahl` mit der Auflösung und `"dotchi": "staunt"` → 3. Einordnung (`vs`, `reihen` oder `zahl`: „so lange arbeitest du dafür“, „pro Tag“) → 4. Kommentar-Frage: „Was hattest du? A, B oder C?“ bzw. eine eigene Erfahrung („Was hat deiner gekostet?“) | Führerschein ✅ (#86), Kind bis 18 ✅ (#87), GTA-5-Umsatz ✅ (#88), dann: ein ICE, eine Minute Fernsehwerbung, ein Weihnachtsbaum, ein Kilo Safran, ein Ticket für die ISS |
| ⏳ **Seit deiner Geburt / nach Alter** | 1 | Hook (`titel`) → `reihen` mit Altersstufen (mit 18 / 25 / 30 / 40 / 50), `unten`: „Wie alt bist *du*?“ → eine absurde Hochrechnung (`zahl`) → Kommentar-Frage: „Wie alt bist du – und wie viel wäre es?“ | 1 € pro Tag ✅ (#89), dann: so viele Tage hast du gelebt, so lange hast du geschlafen, so viel hast du schon verdient (Median), so viele Stunden am Handy |
| 🎭 **Sketch mit Dotchi** | 2 | 1–2 `bild`-Szenen mit Sprechblasen (`sagt`) – eine Alltagssituation, die jeder kennt; Dotchi tritt als Figur auf (`"wer": "dotchi"`) und sagt den trockenen Spruch → 2–3 Szenen mit der echten Rechnung → `urteil` → Kommentar-Frage als A/B oder JA/NEIN | Meeting statt Mail ✅ (#90), „Wir sind doch eine Familie“ ✅ (#91), dann: „Ich zahl später“ (Ratenkauf), der Kollege mit dem Lieferdienst, „Nur kurz zu IKEA“, Abo-Falle im Fitnessstudio im Januar |
| 🏆 **Rangliste** | 0–1 | `reihen` mit `"umgekehrt": true` (Platz 5 zuerst, Platz 1 zuletzt) und `hervor` für Platz 1 | die 5 teuersten Städte für Miete, die 5 bestbezahlten Ausbildungen – nur mit Quelle |

Regeln:
- **Preis-Raten:** Die drei Antworten müssen alle plausibel sein (Faktor 2–3 Abstand), die richtige steht **nicht immer
  an derselben Stelle** (A, B und C abwechseln). Echte Preise nur mit Quelle und Stand im `fuss`. Der gesprochene Satz
  der `raten`-Szene endet mit „Du hast fünf Sekunden.“ Kein `urteil` nötig – der Stempel auf der richtigen Antwort ist das Urteil.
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
| Dezember | Weihnachtsgeschenke-Budget, Glühwein auf dem Markt vs. selbst gemacht, Silvester-Feuerwerk vs. Party |
| Januar | Vorsätze: Fitnessstudio vs. zu Hause, Sparen vs. Konsum, „Dry January“ – was Verzicht spart |
| Frühling | Fahrrad statt Auto, Grillen: Fertig vs. selbst gemacht, Urlaubsplanung früh vs. last minute |
| Sommer | Klimaanlage vs. Ventilator, Freibad vs. Baggersee, Urlaub: Flug vs. Zug |
| Herbst | Herbstmode, Halloween-Kostüm kaufen vs. selbst gemacht, Heizperiode |

## Phase 2: nach 4 Wochen

Zahlen in Metricool/TikTok auswerten (Aufrufe, Zuschauzeit, Kommentare, Shares pro Thema und Format) –
die besten Themen ausbauen, schwache reduzieren. Diesen Plan dann anpassen.
