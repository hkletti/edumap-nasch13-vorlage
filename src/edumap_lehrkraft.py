"""Lehrkraft-Edumap für dieses Fach (JSON-Import in Edumaps: Map erstellen → Importieren → Datei).
Keine Passwörter, keine Lösungen, keine Daten von Lernenden, kein Vorlesen. Nicht von der Map der Lernenden aus verlinken.
Aufruf (nach build.py, edumap.py und node src/verstecke.js): python3 -I src/edumap_lehrkraft.py → edumap/lehrkraft-<repo>.json
Vorher in config.json eintragen: schueler_map (Freigabe-Link der Map für die Lernenden), lehrkraefte, kontakt, iserv_codes (Nummer der Sammel-Abgabe)."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
C = json.loads((R / 'src/config.json').read_text(encoding='utf-8'))
ISC = C.get('iserv_codes') or 0   # eine Sammel-Abgabe je Fach und Klasse
CT = f"{C['klasse']} · {C['fach_name']} · Lerncheck-Codes"
VS = json.loads((R / 'src/verstecke.json').read_text(encoding='utf-8')) if (R / 'src/verstecke.json').exists() else []
B = f"https://{C['owner']}.github.io/{C['repo']}/"
ISV = C.get('iserv_base', 'https://bbs2wob.de/iserv/exercise/show/').replace('/exercise/show/', '/exercise/manage/exercise/show/')
FN, F, SHORT = C['fach_name'], C['fach'], C['short']
SMAP = C.get('schueler_map') or B
LCDAUER = f"{C['lcmin']} Min."
VDAUER = '1 Min. Vortrag' if C['vortrag'] == 60 else '2 Min. Vortrag'
C_START, C_DID, C_UNT, C_VOR, C_NOT, C_HILFE, C_K = '#1e293b', '#0f766e', '#6d28d9', '#b45309', '#15803d', '#475569', '#85144b'


def box(title, content, subject=None, color=None, flags='0'):
    return {"title": title, "content": content, "subject": subject, "booktime": None, "booklimit": "0", "color": color, "flags": flags,
            "ratingmode": "0", "position": None, "visiblefrom": None, "visibleuntil": None, "extras": None}


def col(title, boxes, color=None, ann=None, wide='0'):
    return {"title": title, "visiblefrom": None, "visibleuntil": None, "annotation": ann, "color": color, "flags": "0", "widthmode": wide, "extras": None, "boxes": boxes}


def k(text, url):
    return f"{{#{text}}}{{{url}}}"


NB = k('📒 Notenbuch öffnen', B + 'notenbuch.html')

willkommen = box('👋 Schön, dass du dabei bist!', f"""Hier steht alles, was du als Lehrkraft für **{FN}** brauchst: **was du wann tust** und **welche Links du dafür brauchst**.

🚀 Die Klasse arbeitet wie ein **Startup** der Nachhaltigen Schülerfirma 13 der BBS II Wolfsburg (NaSch13): mit Plan, kurzen Arbeitsblättern und einem Lerncheck je Einheit.

✨ **Du sparst Zeit:** Die Blätter prüfen sich selbst, der Lerncheck zeigt die Note sofort, und das **Notenbuch** macht die Notenliste per Kopieren und Einfügen.

👉 Arbeite die Spalten **von links nach rechts** ab.""", 'Start', C_START)
weg = box('🗺️ Dein Weg in 4 Etappen', f""" 1. {k('🌱 Die Idee dahinter', '!#d1')} (2 Minuten lesen)
2. {k('📅 Im Unterricht', '!#u1')} (Schritt 1–4)
3. {k('🎤 Kurzvortrag anhören', '!#v1')} (Schritt 5–6)
4. {k('🎓 Noten holen', '!#n1')} (Schritt 7–9)

{k(f'🏫 {SHORT}: Links und IServ', '!#b0')}

Hakt etwas? {k('🆘 Hilfe', '!#h1')}""", 'Start', C_START)
regeln = box('📌 Die 3 Regeln für die Klasse', """ 1. **Arbeitsblätter: kein Code.** Die Klasse übt, prüft sich selbst (✓/✗) und gibt **nichts** in IServ ab. Blätter zählen als **Mitarbeit**.
2. **Lerncheck: mit Code.** Am Ende jeder Einheit gibt es einen Lerncheck. Nur **der Code** geht in IServ.
3. **Note sofort, Kurzvortrag manchmal.** Der Lerncheck zeigt die Note sofort. Etwa 1 von 6 wird zum **Kurzvortrag** gelost.

💡 So steht es auch oben auf jedem Blatt im gelben bzw. grünen Kasten.""", 'Start', C_START)
links = box('🔗 Die wichtigsten Links', f"**Für die Noten:**\n\n{NB}\n\n{k('🧭 Lernenden-Edumap', SMAP)}\n\n{k('🌐 Alle Blätter', B)}", 'Links', C_START)

d1 = box('🌱 Warum so?', f"""!#d1
- **Selbstständig lernen:** Jede Person arbeitet im eigenen Tempo, am Handy oder auf Papier.
- **Sofort Rückmeldung:** Die Blätter zeigen ✓ oder ✗, nach 2 Fehlern einen Tipp mit Buchseite. Lösungen stehen nirgends im Netz.
- **Scrum im Kleinen:** Plan-Blatt mit Burndown, Tages-Notiz, Rückblick. Erst Einzelarbeit, Gruppe freiwillig.
- **Fair und KI-fest:** Der Lerncheck läuft auf Zeit. Der **Kurzvortrag** prüft, ob das Wissen wirklich sitzt.

📚 Grundlage: {C['book']}. Aus dem Buch ist nichts kopiert, es gibt nur Seitenverweise.""", 'Didaktik', C_DID)
d2 = box('🌟 Deine Rolle', """Du bist **Lernbegleitung**, nicht Abfrage-Station.

- Gehe herum, frag: „Wo hakt es? Was sagt der Tipp?“
- Lob konkret: „Das ✓ bei Aufgabe 3 hast du dir erarbeitet.“
- Wer fertig ist, hilft anderen oder macht den Lerncheck.

👉 Deine Zeit geht ins **Begleiten**, nicht ins Korrigieren.""", 'Didaktik', C_DID)

kirsche = box('🍒 Kirsch-Arcade: Spiele, Liga, Witze', f"""**Was ist das?** Auf jedem Arbeitsblatt ist **ein Emoji** ein Geheimnis. Wer es **dreimal schnell antippt**, öffnet ein kleines Spiel: 🍒 **Kirschfall** (Kirschen-Kisten stapeln), 🐍 **Kirschschlange**, 🐛 **Wurmfeld** (Würmer finden). Eigene Spiele, laufen auf Handy, Tablet und PC.

**Zählt nie für die Note.** Lernchecks, Notenbuch und Vortragskarte haben keine Spiele.

🏆 **Großkirschig-Liga:** Bestenliste mit Spitznamen wie „Flinke Giraffe 42“, keine echten Namen. {'Die Liste ist gemeinsam für alle Geräte.' if C.get('liga_api') else 'Ohne eigenen Webspace zählen die Punkte je Gerät.'}{(' Ganz oben stehen fest ' + ' und '.join(C['jedi']) + ' als „' + C.get('jedi_rang', 'Großkirsch-Jedi') + '“ – unschlagbar.') if C.get('jedi') else ''}
{k('🏆 Liga ansehen', B + 'bestenliste.html')}

**Die witzigen Sachen:**
-- Nach richtigen Antworten kommt ab und zu „**Großkirschiger Move!**“. **großkirschig** = groß gedacht und funktioniert wirklich, **kleinkirschig** = kleinkariert gedacht. Gern ganz ernsthaft im Unterricht mitbenutzen.
-- Auf etwa jedem dritten Blatt steht unten „🐬 **Für Neugierige**“: eine Witzfrage mit Antwort zum Aufklappen.
-- Wer **42** in ein Textfeld schreibt, bekommt einen kleinen Gag. Das Blatt zeigt trotzdem ✗.

**Tipp:** Stört das Spielen, reicht die Ansage „Erst Blatt fertig, dann Liga“.""", 'Kirsch-Arcade', C_K)
zeilen = []
for v in VS:
    w = v['where']
    m = re.match(r'^(\d+) ', w)
    ort = f'Aufgabe {m.group(1)}' if m else f'„{w}“' if len(w) < 45 else f'„{w.rsplit(" ", 1)[0]} …“'
    zeilen.append(f"-- {v['code']}: {v['e']} bei {ort} → {v['g']}" + (' · 🐬' if v['bonus'] else ''))
wo = box('🔍 Wo die Geheimnisse stecken', "Bitte **nicht an die Klasse weitergeben**, das Suchen gehört zum Spaß. 🐬 = Blatt hat eine Witzfrage.\n" + ('\n'.join(zeilen) or '(Liste fehlt: erst node src/verstecke.js laufen lassen.)'), 'Kirsch-Arcade', C_K)

u1 = box('📱 Schritt 1 · Map zeigen', f"""!#u1
Zeig der Klasse die **Lernenden-Edumap** (Beamer oder Link in IServ). Dort finden alle ihre Einheiten und die Blätter.

{k('🧭 Lernenden-Edumap', SMAP)}

💡 Ohne Anmeldung, am Handy oder PC. Jedes Blatt hat einen QR-Code und lässt sich drucken.""", 'Unterricht', C_UNT)
u2 = box('📋 Schritt 2 · Plan-Blatt', """Zu Beginn jeder Einheit füllt jede Person ihr **Plan-Blatt** aus (kein Code).

- Was nehme ich mir vor? Bis wann?
- **Burndown:** Jede Woche eintragen, wie viel noch offen ist.

💡 2 Minuten am Stundenanfang reichen: „Schaut kurz auf euren Plan.“""", 'Unterricht', C_UNT)
u3 = box('📄 Schritt 3 · Blätter bearbeiten', """Die Klasse arbeitet **von oben nach unten** durch die Blätter.

- Das Blatt zeigt sofort ✓ oder ✗, nach 2 Fehlversuchen einen **Tipp**.
- Freitexte prüft es auf Mindestlänge und Fachbegriffe („Hast du an … gedacht?“).
- Aufgaben mit **Kürzel-Feld**: Die Person zeigt dir das Ergebnis, du trägst dein Kürzel ein.
- **Nichts abgeben.** Die Blätter zählen als Mitarbeit.""", 'Unterricht', C_UNT)
u4 = box('🔑 Schritt 4 · Lerncheck', f"""Am Ende jeder Einheit: **Lerncheck** ({LCDAUER}), allein, Seite nicht verlassen.

Am Ende sieht die Person sofort:
- **Punkte, Prozent und Note** (IHK-Schlüssel: 1 ab 92 %, 2 ab 81 %, 3 ab 67 %, 4 ab 50 %, 5 ab 30 %)
- ihren **Code** → in IServ in die Sammel-Abgabe „{CT}“, jeder neue Code in eine neue Zeile
- ob sie zum **Kurzvortrag** muss

💡 Sag vorher: „Handy auf leise, Seite nicht wechseln. Wer die Seite verlässt, muss immer vortragen.“""", 'Unterricht', C_UNT)

v1 = box('🎤 Schritt 5 · Wer muss vortragen?', f"""!#v1
Der Lerncheck lost **automatisch**: etwa **1 von 6**, und **immer**, wenn jemand die Seite verlassen hat oder in unter 3 Minuten fertig war.

- Die Person sieht ihr **Thema** (meist die erste falsche Frage) und: „Komm in der nächsten Stunde zu **{C['talk_who']}**.“
- Die Note ist bis dahin **vorläufig**.

💡 Du musst nichts auslosen. Die offenen Vorträge zeigt das **Notenbuch**.""", 'Kurzvortrag', C_VOR)
v2 = box('✅ Schritt 6 · Vortrag anhören und bestätigen', f"""Die Person kommt mit der **Vortragskarte** auf dem Handy ({VDAUER}).

 1. Zuhören und auf der Karte die **Kernpunkte abhaken**.
2. Mindestens die Hälfte genannt = **bestätigt**. Mit dem Finger unterschreiben.
3. Die Karte zeigt einen **V-Code**. Den gibt die Person in derselben IServ-Abgabe ab, in einer neuen Zeile.

⚠️ Nicht bestätigt → der Lerncheck ist **ungültig**. Die Person kann ihn wiederholen.""", 'Kurzvortrag', C_VOR)

n1 = box('📥 Schritt 7 · Codes aus IServ holen', f"""!#n1
 1. In IServ die Abgabe „{CT}“ öffnen (Link in der Klassen-Spalte rechts). Alle Lernchecks der Klasse liegen dort, je Person alle Codes untereinander.
2. **Alles markieren** (Strg+A) und **kopieren** (Strg+C).

💡 Text davor oder dahinter stört nicht. Das Notenbuch findet Codes und Namen selbst.
⚠️ Noch nicht mit echten Lerncheck-Abgaben erprobt: beim ersten Mal genau hinschauen.""", 'Noten', C_NOT)
n2 = box('📒 Schritt 8 · Notenbuch', f"""{NB}

 1. Den kopierten IServ-Text ins Feld einfügen → **„Einlesen“**.
2. Die Notenliste zeigt die Note je Lerncheck und **Ø %**.
3. **„Offene Kurzvorträge“**: nach dem Vortrag **✓** oder **✗** tippen.

🔒 Die Daten bleiben **nur in deinem Browser**. Immer dasselbe Gerät nutzen.""", 'Noten', C_NOT)
n3 = box('📤 Schritt 9 · Ab ins Notenprogramm', """ 1. **Notenprogramm:** Klasse und Fach öffnen → **„Als CSV exportieren“**.
2. **Notenbuch:** **„Namensliste einfügen“** → diese Datei laden (einmal je Klasse).
3. **Notenbuch:** Klasse antippen → **„Datei fürs Notenprogramm“**.
4. **Notenprogramm:** im selben Fach **„Teilleistung importieren“** → Datei wählen. Die Lernchecks zählen **50 %**.
5. Die **Mitarbeit** (Blätter, Unterricht) trägst du selbst ein.

⚠️ Noch nicht im Echtbetrieb getestet. Klappt der Import nicht: Lernchecks als eine Klausur „Lernchecks“ mit 100 Punkten eintragen, Ø % als Punkte.
💾 Zum Schluss im Notenbuch **„Sicherung speichern“**.""", 'Noten', C_NOT)

info = box(f"🏫 {SHORT} · {C.get('bg_lang', C['label'])}", f"""!#b0
**Klasse:** {', '.join(C['klassen'])}
**Lehrkräfte:** {C.get('lehrkraefte', '')}

{k('🧭 Lernenden-Edumap', SMAP)}

{k('🌐 Alle Blätter', B)}""", SHORT, C.get('dark', '#334155'))
lcs = [json.loads(f.read_text(encoding='utf-8'))['title'] for f in sorted((R / 'src/content').glob(C['pfx'] + '*-test.json'))]
isv = box(f'📥 IServ-Abgabe {SHORT}', f"""Hier geben die Lernenden **alle Lerncheck-Codes** ab, in **einer** Abgabe je Fach und Klasse. Jeder neue Code (auch der V-Code) kommt in eine neue Zeile, alte bleiben stehen.

{k('📥 ' + CT + ' (Lehrkraft-Ansicht)', ISV + str(ISC)) if ISC else '⚠️ IServ-Nummer fehlt noch: in config.json bei iserv_codes eintragen.'}

Gilt für {len(lcs)} Lernchecks: {', '.join(t.replace('Lerncheck ' + FN + ' ', '') for t in lcs)}.

💡 In IServ: Titel „{CT}“, Tag **NaSch13**. Das Notenbuch merkt sich schon eingelesene Codes.""", SHORT, C.get('dark', '#334155'))

h1 = box('🆘 Wenn etwas hakt', """!#h1
**„Wann bekomme ich einen Code?“** → Nur im Lerncheck. Blätter geben keinen Code.

**Blatt zeigt immer ✗** → Tipp lesen, Buchseite nachschlagen. Hilft das nicht: Blatt und Aufgabe notieren und an die verantwortliche Lehrkraft geben.

**Code fehlt in IServ** → Die Person öffnet den Lerncheck auf demselben Gerät noch einmal: Ergebnis und Code sind gespeichert.

**Notenbuch findet keinen Code** → Ganzen Text der IServ-Abgaben kopieren, nicht nur die Namen.

**Person verlässt die Seite im Lerncheck** → Sie muss immer vortragen. So ist es fair für alle.""", 'Hilfe', C_HILFE)
h2 = box('📞 Ansprechpersonen', C.get('kontakt', '') + "\n\nNachhaltige Schülerfirma 13 der BBS II Wolfsburg (NaSch13)", 'Hilfe', C_HILFE)

paths = [col('🚀 START', [willkommen, weg, regeln, links], C_START, 'Hier beginnst du.', '1'),
         col('🌱 Die Idee dahinter', [d1, d2, kirsche, wo], C_DID, 'Didaktik in 2 Minuten'),
         col('📅 Im Unterricht', [u1, u2, u3, u4], C_UNT, '⬇ Schritt 1–4'),
         col('🎤 Kurzvortrag', [v1, v2], C_VOR, 'Schritt 5–6'),
         col('🎓 Noten', [n1, n2, n3], C_NOT, 'Schritt 7–9'),
         col(f'🏫 {SHORT}', [info, isv], C.get('dark', '#334155'), ', '.join(C['klassen'])),
         col('🆘 Hilfe', [h1, h2], C_HILFE, None)]
m = {"formatversion": 3, "format": "Edumaps map export. Documentation: https://www.edumaps.de/docs/json",
     "mapdata": {"title": f"LEHRKRAFT · {F} · {SHORT} – NaSch13",
                 "subtitle": "Für Lehrkräfte · Nachhaltige Schülerfirma 13 der BBS II Wolfsburg · BBS II Wolfsburg Berufsbildende Schulen",
                 "tags": f"Lehrkraft {FN} NaSch13 Lerncheck Noten", "mapbg": C.get('color', '#f3f4f6'), "mapfont": "0", "mapformat": "0",
                 "maptype": "0", "flags": "0", "language": "de", "extras": None,
                 "mapmessage": f"👋 Für Lehrkräfte {FN}: Fang links bei START an. In 9 Schritten durch Unterricht, Kurzvortrag und Noten."},
     "paths": paths}
out = R / 'edumap' / f"lehrkraft-{C['repo']}.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
print(out, out.stat().st_size, sum(len(p['boxes']) for p in paths))
