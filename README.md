# EduMap nach NaSch13 Vorlage

Leere Vorlage für Arbeitsblätter, Lernchecks mit Sofort-Note, Kurzvortrag, Notenbuch, Kirsch-Arcade und Edumaps nach dem Vorbild der **Nachhaltigen Schülerfirma 13 der BBS II Wolfsburg** (NaSch13), BBS II Wolfsburg Berufsbildende Schulen.

Sie enthält nur die Technik und **eine Beispiel-Einheit** („Gut präsentieren“), damit man sieht, wie alles aussieht. Keine Lehrbuch-Inhalte, keine Namen, keine Zugangsdaten.

Gedacht für Claude mit dem Skill **„EduMap nach NaSch13 Vorlage“** (`SKILL.md` liegt zum Nachlesen bei). Die Lehrkraft sagt Claude Fach, Klasse und Lehrbuch; Claude baut den Rest.

## Zwei Repositories

Die Quellen enthalten die Lösungen im Klartext. Deshalb gibt es zwei Repositories:

| Repository | Sichtbarkeit | Inhalt |
|---|---|---|
| `nasch13-<bildungsgang>-<fach>-quellen` (aus dieser Vorlage) | **privat** | `src/` (Generatoren, Lösungen), `edumap/`, Werkzeuge |
| `nasch13-<bildungsgang>-<fach>` (leer anlegen) | **öffentlich** | nur der Inhalt von `site/` (die fertigen Seiten), GitHub Pages an |

So einrichten (Klick für Klick):

1. Oben auf dieser Seite **Use this template → Create a new repository**. Name z. B. `nasch13-bfs-hw-deutsch-quellen`, **Private**, **Create repository**.
2. Oben rechts **+ → New repository**. Name z. B. `nasch13-bfs-hw-deutsch`, **Public**, Haken bei **Add a README file**, **Create repository**.
3. Im öffentlichen Repo: **Settings → Pages → Branch: main, Ordner / (root) → Save**. Nach 1–2 Minuten ist `https://<github-name>.github.io/<repo>/` erreichbar.
4. Beide Repositories mit Claude verbinden. Claude baut in den Quellen und kopiert nach jedem Bau den Inhalt von `site/` in das öffentliche Repo.

Nie veröffentlichen: `src/`, `lehrkraft/` (Auswertung mit Lösungen), Klassenlisten, Codes, Noten.

## Ordner

```
src/config.json          Fach, Klasse, Buch, Einheiten, Vortrag, Kürzel … (zuerst ausfüllen)
src/gen/sg.py            Bausteine für Blätter und Lernchecks
src/gen/u0.py, u1.py …   ein Generator je Einheit (u0 = Startblatt; u1 = Beispiel)
src/content/             erzeugte Blätter und Lerncheck-Dateien (*-test.json)
src/build.py             baut site/ (Hashes statt Lösungen, Ablauf-Kasten, „So geht's“-Zeile, QR, Kirsch-Arcade, Notenbuch)
src/edumap.py            Schüler-Edumap → edumap/<repo>.json
src/verstecke.js         Liste der Kirsch-Arcade-Verstecke → src/verstecke.json
src/edumap_lehrkraft.py  Lehrkraft-Edumap → edumap/lehrkraft-<repo>.json
src/iserv.json           IServ-Aufgabennummern je Lerncheck, z. B. {"bs101": 12345}
src/test/pruefen.js      Prüfung: alle Seiten 360/1024 px, Lerncheck 100 %, Notenbuch liest den Code
site/                    fertige Seiten (site/assets/style.css, blatt.js, kirsche.js … werden direkt gepflegt)
extras/liga.php          optional: gemeinsame Bestenliste auf eigenem Webspace (PHP)
```

## config.json

| Feld | Bedeutung | Beispiel |
|---|---|---|
| `owner` | GitHub-Name der Lehrkraft | `mmuster` |
| `repo` | Name des **öffentlichen** Repos | `nasch13-bfs-hw-deutsch` |
| `fach`, `fach_name` | Schild (groß) und Name | `DEUTSCH`, `Deutsch` |
| `pfx`, `codepfx` | Kürzel für Dateien und Codes, je Fach eindeutig | `de`, `DE` |
| `short`, `label`, `bg_lang` | Bildungsgang kurz und lang | `BFS-HW` |
| `klasse`, `klassen` | Klasse(n) | `["BF26HW-1"]` |
| `title`, `schuljahr` | Titel der Übersicht | |
| `book`, `bookshort`, `grundlage` | Lehrbuch (nur Seitenverweise!) und Grundlage | |
| `vortrag` | 120 = Kurzvortrag 2 Min., 60 = Mini-Vortrag 1 Min. | `120` |
| `lcmin` | Minuten Lerncheck | `15` |
| `color`, `farbe`, `dark` | helle Fachfarbe (Map-Hintergrund), Kachelfarbe, dunkle Farbe | |
| `mode` | `bfs` 3 Blätter + Sprint, `be` 2 Blätter, `bes` 1 Blatt + Plan + Mini-Lerncheck | `bfs` |
| `talk_who`, `talk_pct` | zu wem der Kurzvortrag geht, Los-Quote in % | `Frau Muster`, `17` |
| `kuerzel` | Lehrkraft-Kürzel für die Datei fürs Notenprogramm | `mu` |
| `iserv_base` | IServ-Adresse bis `/exercise/show/` | |
| `units`, `pages` | Einheiten und Buchseiten je Einheit | |
| `schueler_map`, `lehrkraefte`, `kontakt` | für die Lehrkraft-Map | |

## Bauen

```
pip install segno                       # einmal (QR-Codes)
cd /tmp
python3 -I <quellen>/src/gen/run.py     # Generatoren → src/content/
python3 -I <quellen>/src/build.py       # → site/ und lehrkraft/auswertung.html
python3 -I <quellen>/src/edumap.py      # → edumap/<repo>.json
node <quellen>/src/verstecke.js         # → src/verstecke.json (Playwright)
python3 -I <quellen>/src/edumap_lehrkraft.py
node <quellen>/src/test/pruefen.js <quellen>
```

Die Beispiel-Einheit vor dem Echtbetrieb ersetzen (`u1.py` umschreiben, `units`/`pages` anpassen) und für jede weitere Einheit eine `u<n>.py` anlegen. Der Lerncheck-Präfix (z. B. `BPRA`) muss je Lerncheck eindeutig sein.

## Noch nicht im Echtbetrieb getestet

- Codes aus IServ kopieren und im Notenbuch einlesen (mit echten Abgaben)
- „Datei fürs Notenprogramm“ → „Teilleistung importieren“ im Notenprogramm der BBS II

Beim ersten Mal genau hinschauen. Ausweg, falls der Import nicht klappt: Lernchecks als eine Klausur „Lernchecks“ mit 100 Punkten eintragen, Ø % als Punkte.

## Bestenliste (optional)

Ohne Server zählt die Großkirschig-Liga je Gerät. Für eine gemeinsame Liste `extras/liga.php` auf einen Webspace mit PHP laden, darin die eigene github.io-Adresse und die Fachnamen eintragen und die Adresse des Skripts in `site/assets/kirsche.js` bei `API` eintragen.
