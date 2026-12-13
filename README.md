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
src/edumap.py            Edumap für die Lernenden → edumap/<repo>.json
src/verstecke.js         Liste der Kirsch-Arcade-Verstecke → src/verstecke.json
src/edumap_lehrkraft.py  Lehrkraft-Edumap → edumap/lehrkraft-<repo>.json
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
| `iserv_codes` | Nummer der **einen** IServ-Abgabe „<klasse> · <fach_name> · Lerncheck-Codes“ (Tag NaSch13), in die die Lernenden alle Codes untereinander schreiben. 0 = noch nicht angelegt | `12345` |
| `units`, `pages` | Einheiten und Buchseiten je Einheit | |
| `schueler_map`, `lehrkraefte`, `kontakt` | für die Lehrkraft-Map | |
| `liga_api` | Adresse der Liga. Standard: die gemeinsame NaSch13-Liga der BBS II. Leer = Bestenliste nur je Gerät | `https://kletti.uber.space/liga/liga.php` |
| `jedi`, `jedi_rang` | feste, unschlagbare Plätze ganz oben in der Liga und ihr Rang. In der gemeinsamen NaSch13-Liga überall gleich lassen | `["Herr Schlüter", "Herr Kletti"]`, `Großkirsch-Jedi` |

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

## IServ

Je Fach und Klasse gibt es **eine** Abgabe „<klasse> · <fach_name> · Lerncheck-Codes“ mit Tag „NaSch13“ (nur Texteingabe). Die Lernenden schreiben jeden neuen Code (auch den V-Code vom Kurzvortrag) in eine neue Zeile, alte Codes bleiben stehen. Die Nummer aus der Adresse kommt in `iserv_codes`, danach neu bauen. Das Notenbuch merkt sich schon eingelesene Codes.

Codes einlesen ist im Echtbetrieb erprobt: je Person die Abgabe-Seite öffnen, Text kopieren, im Notenbuch einfügen, „Einlesen“. Steht danach „(ohne Namen)“ in der Liste: Note antippen → „Gehört zu:“ → Person wählen.

## Namensprüfung im Lerncheck

`site/assets/namen.js` enthält nur Fingerabdrücke der Namen (keine Namen). Leer = keine Prüfung. Erzeugen: Notenbuch → Fach → „Namensliste einfügen“ → „Datei für die Namensprüfung“ → `namen.js` in `site/assets/` ersetzen und veröffentlichen. Neue Person in der Klasse: Liste neu laden, Datei neu erzeugen.

## Noch nicht abschließend getestet

- „Datei fürs Notenprogramm“ → „Teilleistung importieren“ im Notenprogramm der BBS II

Beim ersten Mal genau hinschauen. Ausweg, falls der Import nicht klappt: Lernchecks als eine Klausur „Lernchecks“ mit 100 Punkten eintragen, Ø % als Punkte.

## Bestenliste

Standard ist die **gemeinsame NaSch13-Liga** der BBS II Wolfsburg: alle Fächer und Lehrkräfte auf einer Liste, mit Herrn Schlüter und Herrn Kletti als feste Plätze oben. Damit die eigenen Seiten dort Punkte eintragen dürfen, muss Herr Kletti die eigene Seiten-Adresse `https://<github-name>.github.io` und die eigenen Fachnamen (genau wie `fach_name`) einmal in seiner Liga freischalten. Bis dahin zählen die Punkte nur je Gerät, sonst ändert sich nichts.

Nur auf Wunsch einer Lehrkraft: Soll es nicht die gemeinsame Liste sein, `liga_api` leer lassen (nur je Gerät) oder eine eigene Liga betreiben:

1. Einen Webspace mit PHP 7.4 oder neuer nehmen (z. B. Uberspace oder den Webspace der Schule).
2. In `extras/liga.php` bei `$SEITEN` die eigene Adresse `https://<github-name>.github.io` eintragen und in `$FAECHER` die eigenen Fachnamen eintragen (genau wie `fach_name`).
3. `liga.php` in einen eigenen Ordner hochladen, z. B. `…/liga/liga.php`. Der Ordner muss beschreibbar sein: das Skript legt daneben `liga-daten.json` an.
4. Die Adresse in `src/config.json` bei `liga_api` eintragen und neu bauen. `build.py` schreibt sie oben in `site/assets/kirsche.js`.
5. Prüfen: `bestenliste.html` zeigt „Alle Fächer, alle Klassen, alle Geräte“.

Gespeichert werden nur Spitzname (als Nummern), Fach, Spiel und Punkte, keine IP-Adressen, je Spitzname und Spiel nur der Bestwert. Mit `jedi` lassen sich Lehrkräfte als feste, unschlagbare Plätze ganz oben eintragen (Punkte knapp über der besten Punktzahl der Lernenden); bei einer eigenen Liga anpassen oder leer lassen.
