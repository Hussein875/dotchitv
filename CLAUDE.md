# Dotchi (@dotchi.tv auf TikTok, @dotchitv auf Instagram)

Stand 02.01.2027. Diese Datei gilt vor allen anderen im Repo. Mit dem Inhaber auf Deutsch sprechen.

## Was gerade gilt

- **Serie mit festen Figuren** über Geld und Arbeit: Max ist großspurig (Spruch: „Läuft.“), Tim vorsichtig und weiß oft mehr, dazu die Chefin und eine Kollegin. Dotchi löst am Ende in ein bis zwei Sätzen auf.
- Zwei Figuren wollen Gegensätzliches, einer handelt, danach ist die Lage anders. Zahlen kommen im Gespräch vor, nicht auf eigenen Karten.
- Länge: mindestens 65 Sekunden, Ziel 65 bis 90. Die Minute kommt aus Handlung, nicht aus Strecken.
- Takt: ein Video pro Tag, 19:30 Uhr, TikTok und Instagram.
- **Nichts wird ohne Freigabe eingeplant oder veröffentlicht.**
- Fällt weg: Zahlenkarten, Preis-Raten als eigenes Video, Kalender- und Tierfakten, das immer gleiche Urteil am Schluss.

## Inhalt

- Rechtslage und Zahlen an der Originalquelle prüfen, jede Rechnung nachrechnen. Gehälter als Median brutto Vollzeit mit Quelle und Stand.
- Keine Finanz- oder Anlageberatung, keine Marken schlechtmachen, kein Glücksspiel, keine Krypto-Kurse.
- Tabu: Politik, Wahlen, Kriege, Katastrophen, Kriminalität, Krankheiten als Thema, reale Personen. Kurze Krankmeldung als Job-Situation ist in Ordnung.
- Witz nie auf Kosten von Gruppen.
- Der Begleittext stellt die Frage und verrät die Antwort nicht.
- KI-Kennzeichnung auf TikTok und Instagram an.
- Kein Thema wiederholen, auch nicht unter anderem Titel.

## Team

Drei Agenten liegen in `.claude/agents/`. Reihenfolge für jede neue Folge:

1. `recherche` sucht Thema und Belege.
2. `skript` schreibt die Folge nur mit diesen Belegen.
3. `faktencheck` prüft unabhängig. Bei `NICHT BESTANDEN` geht das Skript mit den Punkten zurück an `skript` und danach noch einmal durch die Prüfung, höchstens zwei Runden. Danach den Inhaber fragen.

Ein bestandener Faktencheck ist keine Freigabe. Erst mit dem ausdrücklichen Ja des Inhabers zu genau diesem Video werden Stimmen aufgenommen, Credits ausgegeben oder Beiträge eingeplant.

## Dateien

- `IDEEN.md`: Ideen des Inhabers, zuerst lesen.
- `TRENDS.md`: Anlässe, gemeinsam mit IQKnacker. Vor dem Ändern `git pull --rebase`, bei Konflikten beide Seiten behalten.
- `REDAKTIONSPLAN.md`: nur noch der Abschnitt „Erkenntnisse aus den Zahlen“ wird gepflegt. Die Regeln aus Phase 1 bis 3 (21 Videos pro Woche, 18 bis 30 Sekunden, Gehalts- und Trendquoten, feste Wochenformate) gelten nicht mehr.
- `README.md` und `generate.py`: Technik des alten Kurzformats (höchstens 30 Sekunden).
