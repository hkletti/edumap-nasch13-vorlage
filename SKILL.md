---
name: edumap-nach-nasch13-vorlage
description: Baut Edumaps mit Arbeitsblättern, Lerncheck mit Sofort-Note, Kurzvortrag, Lehrkraft-Map, IServ-Abgabe und Notenbuch nach der NaSch13-Vorlage (BBS II Wolfsburg), für jedes Fach.
---

# EduMap nach NaSch13 Vorlage

Mit diesem Skill baust du für eine Lehrkraft ein komplettes digitales Lernsystem für ein Fach und eine Klasse, genau nach dem Vorbild der **Nachhaltigen Schülerfirma 13 der BBS II Wolfsburg** (NaSch13). Das System ist an der BBS II Wolfsburg Berufsbildende Schulen entstanden und im Unterricht erprobt (Ernährung, Englisch, Politik). Es funktioniert für jedes Fach, zum Beispiel Deutsch, Mathe oder Religion.

**Schreibregel:** Geschlechtsneutral schreiben, in allen Texten, Titeln und Beschriftungen: „Lernende“, „Lehrkräfte“, „die Person“, „Ansprechpersonen“ statt „Schüler“, „Lehrer“, „Ansprechpartner“. Ausnahme ist nur der Eigenname der nachhaltigen Schülerfirma. Immer „nachhaltige Schülerfirma“ schreiben, nie nur „Schülerfirma“. Voller Name: „Nachhaltige Schülerfirma 13 der BBS II Wolfsburg“ (NaSch13). Die Schule heißt „BBS II Wolfsburg Berufsbildende Schulen“.

## Mit der Lehrkraft arbeiten

- Die Lehrkraft ist keine Programmiererin und kein Programmierer. Erkläre jeden Schritt, den sie selbst machen muss, **Klick für Klick** in einfachen, kurzen Sätzen. Keine Fachwörter ohne Erklärung.
- Frag zu Beginn nur das Nötigste (siehe „Start-Fragen“). Alles andere entscheidest du nach dieser Vorlage.
- **Erst ein Beispiel zeigen, dann alles bauen.** Bau zuerst eine Einheit (Plan-Blatt, ein Blatt, Lerncheck) und zeig sie als Vorschau. Erst nach dem Okay die restlichen Einheiten.
- Alles, was Lernende sehen (online stellen, Edumap ändern, IServ-Aufgaben anlegen), erst nach ausdrücklichem Okay der Lehrkraft.
- Keine Namen von Lernenden, Noten, Passwörter oder Zugangsdaten in Repositories, Edumaps, Gedächtnis oder an externe Dienste. Namen und Codes verarbeitet nur das Notenbuch im Browser der Lehrkraft.

### Start-Fragen (einmal, gesammelt)
1. Fach, Bildungsgang und Klasse (z. B. „Deutsch, BFS Hauswirtschaft, BF26HW-1“).
2. Welches Lehrbuch haben die Lernenden (Titel, Verlag, Jahr)? Welche Themen/Einheiten kommen im Halbjahr dran (oder: Rahmenrichtlinien nehmen)?
3. Zu wem gehen die Lernenden für den Kurzvortrag („zu Herrn/Frau …“)? Gibt es eine zweite Lehrkraft im Fach?
4. GitHub-Benutzername der Lehrkraft (für die Web-Adresse `https://<name>.github.io/<repo>/`).
5. Soll die Kirsch-Arcade (versteckte Mini-Spiele) dabei sein? Standard: ja. Die Bestenliste läuft über die gemeinsame NaSch13-Liga (Standard, siehe Abschnitt 10).

## Was zum System gehört

| Teil | Für wen | Wo |
|---|---|---|
| Arbeitsblätter (Übungsblätter, Plan-/Sprint-Blatt je Einheit) | Lernende | GitHub Pages, verlinkt in der Lernenden-Edumap |
| Lerncheck je Einheit mit Sofort-Note und Kurzvortrag-Los | Lernende | GitHub Pages |
| Vortragskarte (`vortrag.html`) | Lernende + Lehrkraft | GitHub Pages |
| Lernenden-Edumap | Lernende | nds.edumaps.de, öffentliche Freigabe |
| Lehrkraft-Edumap | Lehrkräfte | nds.edumaps.de, eigene Map, nicht von der Lernenden-Map verlinkt |
| Eine IServ-Abgabe je Fach und Klasse („… · Lerncheck-Codes“) | Lernende sammeln dort alle Codes untereinander | IServ der Schule |
| Notenbuch (`notenbuch.html`) | Lehrkraft | GitHub Pages, Daten nur im Browser |
| Datei fürs Notenprogramm der BBS II | Lehrkraft | Export aus dem Notenbuch |
| Kirsch-Arcade + Bestenliste | Lernende (freiwillig, keine Note) | in den Blättern versteckt, gemeinsame NaSch13-Liga |

## Grundregeln des Systems (nicht ändern)

1. **Blätter geben keinen Code und werden nicht abgegeben.** Sie zählen als Mitarbeit. Einen Code gibt es nur im Lerncheck; nur der Code geht in IServ. Das steht oben auf jedem Blatt im Ablauf-Kasten.
2. **Selbstkontrolle ohne Lösung:** Jedes Feld zeigt sofort ✓ oder ✗, nie die Lösung. Ab dem 2. Fehlversuch kommt ein Tipp mit Buchseite. Im HTML stehen nur SHA-256-Hashes der Antworten, nie die Antwort selbst.
3. **Eigene Aufgaben, nichts aus dem Buch kopieren.** Nur Seitenverweise („Buch S. 34–36“). Keine Texte, Bilder, Hörtexte oder Aufgaben aus Verlagswerken übernehmen. Eigene Beispiele aus der nachhaltigen Schülerfirma (Kaffeebar, CoffeeMedia-Bike, Events, Einkauf) nutzen.
4. **Am Handy ausfüllbar, druckbar, ohne Login.** Eingaben bleiben nur im Browser des Geräts (localStorage).
5. **Note kommt aus dem Lerncheck.** Die Lernenden sehen sie sofort. Notenschlüssel IHK: 1 ab 92 %, 2 ab 81 %, 3 ab 67 %, 4 ab 50 %, 5 ab 30 %, darunter 6. Prozent werden abgeschnitten, nie aufgerundet.
6. **KI-resilient:** Lerncheck mit Zeitlimit und Seite-verlassen-Zähler; zufällig gelost (Standard 17 %, etwa 1 von 6) und immer bei Auffälligem (Seite verlassen oder unter 3 Minuten fertig) muss ein Kurzvortrag gehalten werden. Wird er nicht bestätigt, ist der Lerncheck ungültig.
7. **Einfache Sprache**, kurze Sätze, Anweisungen gut sichtbar.

## 1. Einrichten (einmalig)

1. **Zwei Repositories** (die Quellen enthalten Lösungen, die Seiten sind öffentlich): Die Lehrkraft öffnet die **Vorlage** https://github.com/hkletti/edumap-nasch13-vorlage → **Use this template → Create a new repository** → Name `nasch13-<bildungsgang>-<fach>-quellen`, z. B. `nasch13-bfs-hw-deutsch-quellen`, **Private**. Dann **+ → New repository** → `nasch13-bfs-hw-deutsch`, **Public**, mit README.
2. Im öffentlichen Repo: **Settings → Pages → Branch: main, Ordner / (root) → Save**. Nach 1–2 Minuten ist die Seite unter `https://<name>.github.io/<repo>/` online. Nach jedem Bau kopiert Claude den Inhalt von `site/` aus den Quellen in das öffentliche Repo (nie `src/` oder `lehrkraft/`). Das README der Vorlage beschreibt alle Felder und Befehle.
3. Claude muss beide Repos lesen und schreiben dürfen (in Claude: GitHub verbinden, beide Repositories zum Projekt hinzufügen).
4. In `src/config.json` eintragen (Details im README der Vorlage): Kürzel `pfx` (2 Kleinbuchstaben, z. B. `de`) und `codepfx` (z. B. `DE`), Repo- und GitHub-Name, Fach, Bildungsgang, Klasse, Titel, Lehrbuch, Einheiten mit Buchseiten, Vortragslänge (60 oder 120 Sekunden), Lerncheck-Minuten, helle Fachfarbe, Modus (`bfs` = 3 Blätter je Einheit + Sprint-Blatt, `be` = 2 Blätter, `bes` = 1 Blatt + einfacher Plan + Mini-Lerncheck), zu wem der Kurzvortrag geht, Los-Quote (17). `liga_api` und `jedi` so lassen (gemeinsame Liga).
5. **Quellen privat halten:** `src/` enthält die Antworten im Klartext und bleibt im privaten Quellen-Repo. Ordner `lehrkraft/` (Auswertung mit Lösungen) nie hochladen.

## 2. Inhalte schreiben

Aufbau je Einheit n (Dateinamen mit Präfix `pfx`):
- `<pfx>n00-1` Plan-/Sprint-Blatt (Ziel, Backlog, Burndown-Diagramm, Tagesnotiz/Stand-up als Selbstnotiz, Review, Retro als Selbstreflexion; Scrum zuerst als Einzelarbeit, Gruppe nur freiwillig)
- `<pfx>n01-1 … -3` Übungsblätter
- `<pfx>n01-lc` Lerncheck (aus `<pfx>n01-test.json`)
- Einheit 0: `<pfx>001-1` Startblatt („So arbeiten wir“, noch kein Code)

Die Blätter entstehen aus Python-Generatoren in `src/gen/u<n>.py` mit den Bausteinen aus `src/gen/sg.py` (die Beispiel-Einheit `u1.py` der Vorlage zeigt alle Bausteine):
- `sheet(slug, titel, blatt, einheit, buchverweis, sdg, mission, ziel, [tasks], nachhaltigkeit, [fertig-wenn])`
- `task(überschrift, anweisung, *felder, pts=…, tip=…, think=[…])` mit Feldern `sel()` (Auswahl, erste Option richtig, Anzeige wird sortiert), `inp()` (kurze Eingabe, `ans=` feste Lösung, Alternativen als Liste), `ta()` (Freitext, `mn=` Mindestwörter, `terms=` Pflichtbegriffe: Gruppen mit `;`, Alternativen mit `|`), `chk()`, `tf()` (richtig/falsch), `assign()` (zuordnen), `grid()`, `info()`, `rule()`, `kuerzel()` (Lehrkraft bestätigt mündlich mit Kürzel), `buch()` (Seitenverweise)
- `V("Lies")` markiert das Arbeitsverb (daraus entsteht die „So geht's“-Zeile)
- Jedes Blatt: Mission (Geschichte aus der nachhaltigen Schülerfirma), Ziel, 3–5 Aufgaben, SDG-Bezug, „Fertig, wenn …“
- Lerncheck: `test(slug, tid, prefix, titel, einheit, buchverweis, [mc(...)], talks, praxis, nMc=12)`. `prefix` = 3–4 Großbuchstaben, je Lerncheck eindeutig (z. B. `DLES`). `talks` = 4 Vortragsthemen mit je 4 Kernpunkten, jede Frage trägt `tk=` (Thema), damit das Los das Thema der ersten falschen Frage nimmt. `praxis` = Praxisthema aus der nachhaltigen Schülerfirma. Mindestens 3 Fragen mehr als `nMc`.

Länge: Lerncheck 12 Fragen (BES: 8), 15 Minuten (BES: 10). Blätter so, dass sie in einer Unterrichtsstunde machbar sind.

## 3. Bauen und prüfen

```
cd /tmp && python3 -I <ordner>/src/gen/run.py      # Generatoren → src/content/
python3 -I <ordner>/src/build.py                    # src/content → site/ (auch Liga-Einstellungen in kirsche.js)
python3 -I <ordner>/src/edumap.py                   # → edumap/<repo>.json
node <ordner>/src/verstecke.js                      # Kirsch-Verstecke → src/verstecke.json
python3 -I <ordner>/src/edumap_lehrkraft.py         # → edumap/lehrkraft-<repo>.json
node <ordner>/src/test/pruefen.js <ordner>          # Seiten, Lerncheck, Notenbuch prüfen
```
(`pip install segno` für QR-Codes, falls nötig.)

`build.py` erledigt automatisch: Antworten → Hashes, Ablauf-Kasten oben auf jedem Blatt, „So geht's“-Zeile unter jeder Aufgabe, QR-Code + Kurzlink, Kirsch-Arcade-Emoji auf Blättern und Übersicht, Lerncheck-Seiten, Vortragskarte, Notenbuch, Übersicht `index.html`.

Prüfen vor jedem Veröffentlichen (Playwright ist im Claude-Container da; einen lokalen Server mit `page.route` simulieren, wie `src/test/pruefen.js` es tut):
- jede Seite bei 360 px und 1024 px ohne JavaScript-Fehler und ohne waagerechte Überbreite
- je Blatt ein richtiges und ein falsches Beispiel: ✓/✗ erscheint, Speichern + Neuladen klappt, Druckansicht sauber
- je Lerncheck: alle richtigen Antworten → 100 % und Note 1; Hash jeder Frage passt zum Schlüssel
- keine Lösung im Klartext in `site/` (nach `data-ans` und Antworttexten suchen)
- alle Links erreichbar

Dann die Quellen im privaten Repo committen und den Inhalt von `site/` ins öffentliche Repo kopieren (jeweils Branch + Pull Request, Merge erst nach Okay der Lehrkraft).

## 4. Lerncheck mit Sofort-Note und Kurzvortrag

- Ablauf für Lernende: Lerncheck allein, Seite nicht verlassen → am Ende Punkte, Prozent, Note (vorläufig, falls Vortrag gelost) und ein **Ergebniscode** → Code in die Sammel-Abgabe „<Klasse> · <Fach> · Lerncheck-Codes“ eintragen, in eine neue Zeile unter die alten Codes.
- Bei Los: Vortragskasten mit Thema und „zu Herrn/Frau … in der nächsten Stunde“, Knopf **Vortragskarte**. Die Lehrkraft öffnet die Karte, hakt die Kernpunkte ab (mindestens die Hälfte = bestätigt), Fingerunterschrift → **V-Code**. Den V-Code geben die Lernenden in **dieselbe** Sammel-Abgabe ab, ebenfalls in einer neuen Zeile.
- Der Code enthält Präfix, Klasse, Antworten und Zeit; das Notenbuch liest ihn ohne Server aus. Vom Namen steckt nur ein kurzer Fingerabdruck (12 Bit) im Code, nie der Name selbst.
- **Namensprüfung:** Der Lerncheck startet nur mit einem Namen aus der Klassenliste („genau wie in IServ, keine Spitznamen“; erster Vorname allein reicht, Reihenfolge egal). `site/assets/namen.js` enthält nur die Fingerabdrücke (`window.NASCH_NAMEN = [...]`), keine Namen; leer = keine Prüfung. Erzeugen: Notenbuch → Fach → **„Datei für die Namensprüfung“** (nach „Namensliste einfügen“) → Datei `namen.js` in `site/assets/` ersetzen, veröffentlichen. Unbekannter Name → Hinweis „Bist du neu in der Klasse? Dann sag deiner Lehrkraft Bescheid“. Neue Person: Lehrkraft lädt die neue Liste ins Notenbuch und erzeugt `namen.js` neu. Claude berechnet die Fingerabdrücke nie selbst aus Namen. Grenze: Etwa 1 von 100 falschen Namen rutscht durch, dafür kann niemand Namen zurückrechnen.
- **Lerncheck-Fragen nach dem ersten Einsatz nie umformulieren, löschen, einfügen oder umsortieren** (die Reihenfolge der Antworten hängt am Fragetext; alte Codes würden falsch gewertet). Sicher ist nur, einen falschen Ablenker-Text zu tauschen. Immer an allen Stellen ändern: Generator, `*-test.json`, `site/assets/tests/*.js`, danach neu bauen und vergleichen.
- Technische Grenzen: Multiple Choice höchstens 7 Optionen; Zahl-Antworten ganzzahlig 0–4094.
- Bekannte Schwäche (offen sagen): Wer sich technisch auskennt, könnte Antworten aus den Hashes durchprobieren. Gegenmittel ist der Seite-verlassen-Zähler mit Pflichtvortrag.

## 5. Lernenden-Edumap

- Edumaps hat keine Programmierschnittstelle. Der Weg ist ein **JSON-Import**: `edumap/<repo>.json` erzeugen → in Edumaps **Map erstellen → Importieren → Datei** → hochladen. Jeder Import legt eine **neue** Map an. Format: https://nds.edumaps.de/docs/json
- Aufbau: Spalte **Start** (Hallo-Kasten mit 4 Schritten, „Zu meiner Einheit springen“, „So arbeitest du“, „🏆 Großkirschig-Liga“), dann je Einheit eine Spalte: Plan/Sprint-Blatt („kein Code“), Blatt 1–3 („kein Code“, „Du gibst nichts ab.“), **Lerncheck (Code → IServ)** mit Knopf zur Sammel-Abgabe und dem Satz „neuer Code in eine neue Zeile, alte stehen lassen“, anonymer Rückblick. Am Ende Spalte „Für Lehrkräfte“ (nur Hinweis, keine Links zur Lehrkraft-Map).
- Start-Nachricht (Fenster beim Öffnen, max. 500 Zeichen) endet mit: „Wichtig: Die Blätter haben keinen Code. Einen Code gibt es nur im Lerncheck.“
- Freigabe: Map bearbeiten → Titel anklicken → **Öffentliche Freigabe** → Speichern. Für Lernende nur den Freigabe-Link mit 4. Segment teilen (`…/<id>/<nr>/<a>/<b>`), ohne Login prüfen. Diesen Link als `schueler_map` in `config.json` eintragen (für die Lehrkraft-Map).
- Aussehen: Hintergrund = helle Fachfarbe, Titel schwarz, Abdunkeln und Unschärfe aus. Box-Farbe dunkel mit `flags: "0"` (farbige Titelleiste, weißer Inhalt). Weiße Schrift auf Farbe nur für Überschriften, nie für Boxen mit Übungen.
- Edumaps-Syntax (getestet): Vorlesen `<audio-de>!Text</audio>` (nur Knopf), Wort mit Lautsprecher `<audio-en>word</audio>`; Sprungmarke `!#u1` in der Box, Link `{#Text}{!#u1}`; Knopf `{#Beschriftung}{https://…}`; anonyme Umfrage `<poll1-hide>…</poll1-hide>`; Sprachübungen `<testN-en>…</testN>` (max. 1 je Box). `$#`-Überschriften sind zu blass → fett nutzen. Spoiler `??` und `<check>` taugen nicht (Spoiler versteckt ganzen Absatz, `<check>` speichert nur mit Login).
- **Vorlesen ohne Emojis:** In Texten, die vorgelesen werden, Emojis und Pfeile weglassen oder ersetzen (→ „dann“, ✓ → „Haken“). `edumap.py` (Funktion `plain`) und `blatt.js` filtern sie schon.
- Live-Maps später ändern: nur im eingeloggten Browser der Lehrkraft (Claude in Chrome). Bearbeiten-Modus: Inhalt steht in `textarea.ta-dataholder` jeder Box; zuerst den neuen Text dort setzen, dann `.materialedit` → Speichern (`.btn-savemat`). Titel: `.dobox-edit` → `input.box-title` → `.btn-savebox`. Nach jeder Änderung Server-Stand neu laden und gegen die Soll-Datei prüfen. Jede Box hat einen „Verlauf“ zum Zurückholen.

## 6. Lehrkraft-Edumap

Eine eigene Map je Fach (`src/edumap_lehrkraft.py`), **nicht** von der Lernenden-Map verlinkt. Motivierend und schön, ohne Vorlesen. Keine Passwörter, Kennungen, Lösungen oder Daten von Lernenden.
Spalten: **Start** (Links: Notenbuch, Lernenden-Map, alle Blätter) · **Idee dahinter** (Selbstkontrolle, Code, Sofort-Note, KI-Resilienz, dazu Kirsch-Arcade mit den Boxen „Spiele, Liga, Witze“ und „Wo die Geheimnisse stecken“) · **Im Unterricht** (1 Map zeigen, 2 Plan-Blatt, 3 Blätter, 4 Lerncheck) · **Kurzvortrag** (5 Wer muss vortragen, 6 abhaken, V-Code) · **Noten** (7 Codes aus IServ holen, 8 Notenbuch, 9 Ab ins Notenprogramm) · je Klasse eine Spalte mit dem Lehrkraft-Link zur Sammel-Abgabe · **Hilfe**.
Titel-Schema: „LEHRKRAFT · <FACH> · <Bildungsgänge>“. Gleicher Import-Weg wie oben.

**Ordnen und mit Lehrkräften teilen (Edumaps):**
- **Ordner** (Meine Maps → Ordner → „Neuer Ordner“): je Klasse ein Ordner mit den Maps der Klasse, dazu ein Ordner „Lehrkraft NaSch13“ für die Lehrkraft-Maps. Ordner enthalten nur Verweise: Maps und Links bleiben gleich, eine Map darf in mehreren Ordnern liegen. Ordner privat lassen (nicht gelistet).
- **Klassen & Gruppen** in Edumaps enthalten nur Lehrkraft-Konten (Lernende haben dort kein Konto). Sie dienen nur zum Teilen: Map → Teilen → **„Mit Gruppe teilen“** → Gruppe wählen → **Lesen** oder **Bearbeiten**. Die Map erscheint bei den Mitgliedern unter „Empfangen“. Zweite Lehrkraft im Fach: Bearbeiten; andere: Lesen. Erneutes Teilen überschreibt die Stufe, Zurücknehmen geht jederzeit.
- Lernende bekommen weiter nur den Freigabe-Link der Lernenden-Map, ohne Anmeldung.

## 7. IServ: eine Sammel-Abgabe je Fach und Klasse

> Diese Schritte nur im eingeloggten Browser der Lehrkraft. Claude liest in IServ keine Abgaben, Namen oder Mails.

**Grundsatz:** Nicht eine Abgabe je Lerncheck, sondern **eine einzige Abgabe je Fach und Klasse**. Alle Lerncheck-Codes und V-Codes einer Person stehen untereinander in ihrem einen Textfeld. Die Klasse steckt im Code, das Notenbuch ordnet selbst zu. Unterrichten mehrere Klassen dasselbe Fach gemeinsam, reicht eine Abgabe für alle (Titel dann mit dem Bildungsgang statt der Klasse).

**Abgabe anlegen** (Lehrkraft klickt, oder Claude in Chrome nach Okay):
1. IServ → **Aufgaben** → **Hinzufügen**.
2. Titel genau: „<Klasse> · <Fach> · Lerncheck-Codes“ (so baut `build.py` ihn aus `klasse` und `fach_name`), z. B. „KLASSE · Deutsch · Lerncheck-Codes“. **Tag: „NaSch13“.**
3. Beschreibung: „Hier sammelst du alle Codes aus den Lernchecks. Jeder neue Code (auch ein V-Code vom Kurzvortrag) kommt in eine neue Zeile. Alte Codes nicht löschen.“
4. Abgabe: **nur Texteingabe**, kein Datei-Upload. Ende: Schuljahresende.
5. Teilnehmende: die Klasse. Weitere Lehrkräfte im Fach: Reiter **Erweitert** → verwaltende Benutzer.
6. Speichern. Die Nummer aus der Adresse (`…/exercise/show/<ID>`) in `src/config.json` bei `iserv_codes` eintragen, neu bauen: alle Lernchecks, die Vortragskarte und beide Edumaps zeigen auf diese Abgabe.

**Codes einsammeln:** Die Abgabe öffnen (Lehrkraft-Ansicht `…/manage/exercise/show/<ID>`), alles markieren und kopieren → im Notenbuch einfügen → **„Einlesen“**. Das Notenbuch findet alle Codes und Namen, ordnet Fach, Klasse und Lerncheck über das Präfix zu, zeigt offene Vorträge und **merkt sich schon eingelesene Codes**. Darum ist es nicht schlimm, wenn jemand später alte Zeilen löscht. Einfach jedes Mal den ganzen Text neu einfügen.

**Im Echtbetrieb erprobt (Dezember 2026):** IServ zeigt Text-Abgaben je Person auf einer eigenen Seite (`…/manage/exercise/<ID>/submission/show/<login>`, mit Pfeilen zur nächsten Person). Die Lehrkraft kopiert je Person den Text (Zeilen „Name · Code“) ins Notenbuch und tippt auf „Einlesen“; mehrere Personen nacheinander gehen auch.
- **„(ohne Namen)“** im Notenbuch: Der eingetippte Name passt zu keinem Namen der Liste (z. B. Spitzname) und vor dem Code stand kein Name. Note antippen → **„Gehört zu:“** → Person wählen. Den Code findet man in IServ mit Strg+F. Schreibt jemand nur den ersten Vornamen oder einen Teil des Nachnamens, ordnet das Notenbuch selbst zu (Hinweis „Name anders geschrieben“). Spitznamen werden absichtlich nicht gemerkt: Es gilt der Name wie in IServ.

## 8. Notenbuch und Notenprogramm der BBS II

- `notenbuch.html` liegt im öffentlichen Repo, lädt die Testdateien und rechnet im Browser. Daten nur im localStorage des Lehrkraft-Geräts. Geräte und Kolleginnen/Kollegen gleichen sich nicht ab: **„Sicherung speichern“** → Datei weitergeben → beim anderen **„Sicherung dazuladen“** (führt zusammen: Neues kommt dazu, doppelte Codes zählen einmal, bei Widerspruch gilt der Stand auf diesem Gerät). **„Sicherung laden“** ersetzt dagegen alles. Eine Sicherung aus einem anderen Notenbuch wird abgewiesen.
- Funktionen: Namensliste laden, Codes einfügen, Noten/Punkte-Ansicht, Ø % je Person (abgeschnitten, ungültig = 0 %, fehlende nicht gezählt, Spalte „Abgaben n von m“), offene Vorträge mit ✓/✗ (✗ = Lerncheck zählt 0 %; ohne Haken geht die vorläufige Note mit), „Gehört zu“ für Codes ohne passenden Namen, Datei für die Namensprüfung, Übersichten, Drucken.
- **Dateinamen sagen, wofür eine Datei ist:** `FUERS-NOTENPROGRAMM-Teilleistung_<Fach>_<Klasse>_<Datum>.csv` (nur diese ins Notenprogramm), `SICHERUNG-Notenbuch_<Fach>_<Datum>.json`, `NUR-ANSEHEN-…csv` (Übersichten, nicht fürs Notenprogramm). Häufiger Fehler: die Übersicht statt der Notenprogramm-Datei importieren.
- **Weg ins Notenprogramm „Notenberechnung – BBS II Wolfsburg“:**
  1. Im Notenprogramm die Klasse + das Fach öffnen → **Als CSV exportieren**.
  2. Im Notenbuch **„Namensliste einfügen“** → diese CSV laden (Namen „Nachname, Vorname“ in derselben Reihenfolge).
  3. Im Notenbuch **„Datei fürs Notenprogramm“** → Klasse wählen → Datei speichern. Format wie der Export: UTF-8 mit BOM, CRLF, alle Felder in Anführungszeichen, `;` getrennt, Spalten Klasse;Fach/Lernfeld;Lehrkraft;Nachname;Vorname;Schriftlich (%);Note schriftlich;Mitarbeit (%);Note Mitarbeit;Gesamt (%);Notenschnitt erlasskonform;Note erlasskonform;Vorschlag nach Prozent;Zeugnisnote;Arbeitsverhalten;Sozialverhalten. Schriftlich (%) = Ø % der Lernchecks, Mitarbeit leer, Lehrkraft = `kuerzel` aus config.json.
  4. Im Notenprogramm **„Teilleistung importieren“** → Datei wählen. Die Mitarbeit trägt die Lehrkraft selbst ein.

> ⚠ **Noch nicht abschließend getestet:** Der Import in das Notenprogramm ist nach Absprache mit dem Programm-Autor gebaut, aber noch nicht mit echten Noten ausprobiert. Unklar ist auch, ob mehrere Teilleistungen gehen, wenn eine zweite Lehrkraft im Fach schon eine importiert. Ausweg: Lernchecks als eine Klausur „Lernchecks“ mit 100 Punkten eintragen, Ø % als Punkte. Beim ersten Mal gemeinsam prüfen.

## 9. Ablauf-Kasten und „So geht's“-Zeile

- **Ablauf-Kasten** oben auf jeder Seite: gelb „📝 Übungsblatt – kein Code“ / „🗓️ Plan-Blatt – kein Code“, grün „🔑 Lerncheck – mit Code“, Leiste „1 Üben › 2 Lerncheck › 3 Code“; am Blattende „✅ Fertig? Dieses Blatt gibst du nicht ab.“
- **„So geht's“-Zeile** unter jeder Aufgabe, automatisch aus den Feldern: 👆 Auswählen · ✏️ Schreiben · ☑️ Kästchen antippen · 🔢 Zahl eintragen · 🎧 Anhören · 🎬 Video ansehen · 📖 Lesen · 🙋 Zeigen und Kürzel holen; darunter, wann ✓/✗ kommt. Leere Felder zeigen „wählen …“ bzw. „mindestens N Wörter“. Im Druck unsichtbar. Wer neue Feldarten erfindet, muss `how_line` in `build.py` ergänzen.
- Beides kommt beim Bauen von selbst; Texte stehen oben in `build.py` (Blöcke „Ablauf-Kasten“ und „So geht's“).

## 10. Kirsch-Arcade (Easter Eggs, freiwillig, zählt nie)

- `site/assets/kirsche.js`, eingebunden auf Blättern und Übersicht, **nie** auf Lerncheck, Notenbuch oder Vortragskarte.
- Je Blatt ist ein Emoji (fest aus der Blatt-ID gewählt) ein Versteck: **3× antippen** startet ein Mini-Spiel (Kirschfall, Kirschschlange, Wurmfeld). Toasts wie „Großkirschiger Move!“ nach richtigen Antworten, Bonusfrage „🐬 Für Neugierige“ auf etwa jedem dritten Blatt, „42“ in ein Textfeld tippen löst einen Gag aus.
- Sprache: „großkirschig“ = groß gedacht und funktioniert, „kleinkirschig“ = kleinkariert. Ernst wie Fachbegriffe einstreuen.
- **Bestenliste** `bestenliste.html`: Spitznamen aus „Adjektiv + Tier + Zahl“ (keine Freitexte, keine echten Namen). Ohne Server zählt die Liste je Gerät.
- **Gemeinsame NaSch13-Liga (Standard, im Echtbetrieb erprobt):** Alle Lehrkräfte der BBS II nutzen eine Liga auf Herrn Klettis Webspace. Die Vorlage hat sie schon eingestellt: `liga_api` = `https://kletti.uber.space/liga/liga.php`, `jedi` = `["Herr Schlüter", "Herr Kletti"]` (feste, unschlagbare Plätze ganz oben, Rang „Großkirsch-Jedi“). Diese Werte nicht ändern, sonst zeigen die Seiten verschiedene Listen. Einmalig nötig: Herr Kletti schaltet die Seiten-Adresse der neuen Lehrkraft (`https://<github-name>.github.io`) und ihre Fachnamen (genau wie `fach_name`) in seiner `liga.php` frei (`$SEITEN`, `$FAECHER`). Sag der Lehrkraft, dass sie ihm beides schickt. Bis dahin zählen die Punkte nur je Gerät, sonst funktioniert alles. Prüfen danach: Liga zeigt „Alle Fächer, alle Klassen, alle Geräte“.
- **Eigene Liga (nur auf Wunsch):** `extras/liga.php` (eine Datei, PHP 7.4 oder neuer) auf einen eigenen Webspace laden, darin `$SEITEN` und `$FAECHER` setzen, Adresse bei `liga_api` eintragen, `jedi` anpassen oder leeren, neu bauen. `liga_api` leer = Liste nur je Gerät. Hochladen auf fremde Server nur mit Okay der Lehrkraft; nichts anderes auf dem Webspace anfassen.
- Die Lehrkraft-Map erklärt Verstecke, Spiele und Liga, die Lernenden-Map hat nur die Box „🏆 Großkirschig-Liga“.

## 11. Fallstricke

- Vor Änderungen an `build.py`: Neubau aus `src/` muss das bisherige `site/` **bitgenau** ergeben; erst dann ändern.
- Nach dem ersten Einsatz Lerncheck-Fragen nicht mehr umbauen (siehe Abschnitt 4).
- Selbstkontrolle: Auswahlfeld prüft sofort, Textfeld beim Verlassen des Felds. Unsinn-Filter für Freitext erst ab 8 Wörtern ohne Komma (sonst werden Wortlisten abgelehnt). Gerade und typografische Apostrophe beide akzeptieren.
- Edumaps blockiert per CSP Bilder und Abrufe von fremden Seiten; Titelbilder selbst hochladen (Edumaps verkleinert auf max. 1000 px, Kachel und Hintergrund sind dasselbe Bild → lieber nur helle Fachfarbe).
- GitHub-Pages-Adressen ändern sich beim Umbenennen des Repos oder Kontos ohne Weiterleitung → Namen von Anfang an festlegen.
- Bei Ablenkern im Lerncheck prüfen, dass keiner auch richtig sein könnte.
- Rechtsstände und Zahlen (Mindestlohn, Wahlalter, Gesetze) vor dem Bauen mit einer Websuche prüfen.
- Lösungen, Auswertungs-Werkzeuge und Klassenlisten nie ins Repo, nie in IServ, nie in Edumaps.
