"""Edumap für die Lernenden nach NaSch13-Vorlage (JSON-Import in Edumaps: Map erstellen → Importieren → Datei).
Aufruf (nach build.py): python3 -I src/edumap.py   → edumap/<repo>.json
Aufbau wie im Echtbetrieb: START (Hallo mit Vorlesen, Springen, So arbeitest du, Liga), je Einheit eine Spalte
(Plan – Blätter (kein Code) – Lerncheck (Code → IServ) – anonymer Rückblick), am Ende „Für Lehrkräfte“.
Vorlesen: Emojis und Zeichen werden vorher entfernt (plain)."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
C = json.loads((R / 'src/config.json').read_text(encoding='utf-8'))
P, MODE, F, FN, SHORT = C['pfx'], C['mode'], C['fach'], C['fach_name'], C['short']
B = f"https://{C['owner']}.github.io/{C['repo']}/"
ISC = C.get('iserv_codes') or 0   # eine Sammel-Abgabe je Fach und Klasse
CT = f"{C['klasse']} · {FN} · Lerncheck-Codes"
IV = C.get('iserv_base', 'https://bbs2wob.de/iserv/exercise/show/')
pages = {f.stem: re.search(r'<title>([^<]*)', f.read_text(encoding='utf-8')).group(1).split(' · ') for f in sorted((R / 'site').glob(P + '*.html'))}
LCNAME = 'Mini-Lerncheck' if MODE == 'bes' else 'Lerncheck'
DAUER = f"{C['lcmin']} Minuten"
VT = 'Mini-Vortrag (1 Minute)' if C['vortrag'] == 60 else 'Kurzvortrag (2 Minuten)'
COLS = ['#b45309', '#0f766e', '#1d4ed8', '#be123c', '#6d28d9', '#0369a1', '#15803d']
LINK = re.compile(r'\{#([^}]*)\}\{([^}]*)\}')


def box(title, content, subject=None, color=None, flags='0'):
    return {"title": title, "content": content, "subject": subject, "booktime": None, "booklimit": "0", "color": color, "flags": flags,
            "ratingmode": "0", "position": None, "visiblefrom": None, "visibleuntil": None, "extras": None}


def col(title, boxes, color=None, ann=None, wide='0'):
    return {"title": title, "visiblefrom": None, "visibleuntil": None, "annotation": ann, "color": color, "flags": "0", "widthmode": wide, "extras": None, "boxes": boxes}


def plain(s):
    """Text zum Vorlesen: ohne Links, Markdown, Emojis und Pfeile."""
    s = LINK.sub(lambda m: m.group(1), s)
    s = s.replace('**', '').replace('*', '').replace('-- ', '').replace('-->', 'dann')
    s = re.sub(r'[<>]', '', s)
    s = s.replace('→', ', dann ').replace('✓', 'Haken').replace('✗', 'Kreuz')
    s = re.sub('[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌀-⏿️‍⃣]', '', s)
    s = re.sub(r'\s*\n+\s*', ' ', s)
    return re.sub(r' {2,}', ' ', s).replace(' ,', ',').replace(' .', '.').strip()


def vorlesen(text):
    return f"<audio-de>!{plain(text)}</audio> 🔊 **Vorlesen lassen**"


def abgabe(tid):
    return (f"{{#📤 Code in IServ abgeben}}{{{IV}{ISC}}}\n\n" if ISC else "") + f"**Abgabe in IServ:** „{CT}“. Steht da schon ein Code: neue Zeile, alte Codes stehen lassen."


n_sh = {'bfs': 3, 'be': 2, 'bes': 1}[MODE]
steps = f""" 1. **Einheit wählen** – im Kasten „Zu meiner Einheit springen“ antippen.
2. **Von oben nach unten** arbeiten: 📋 Plan → 📄 Blätter → ✅ {LCNAME} → 💬 Rückblick
3. **Blätter: nur üben.** Kein Code, keine Abgabe. Das Blatt zeigt sofort ✓ oder ✗.
4. **{LCNAME}: mit Code.** Den Code gibst du in IServ ab. Das gibt deine Note."""
neu = f'Mach zuerst das Startblatt. Dort gibt es **noch keinen Code**. Den ersten Code bekommst du im {LCNAME} von Einheit 1.'
hallo = box('👋 Hallo! Hier startest du', f"""{F} für die **Nachhaltige Schülerfirma 13 der BBS II Wolfsburg** – {C['label']}.

{vorlesen('So geht es in 4 Schritten. ' + steps + ' Ganz neu hier? ' + neu)}

**So geht's in 4 Schritten:**
{steps}

👉 **Ganz neu hier?** {neu}

{{#▶ Startblatt öffnen}}{{{B}{P}001-1}}""", 'Start', '#0f1222')
jump = box('🧭 Zu meiner Einheit springen', '\n'.join(f"{{#Einheit {n}: {t}}}{{!#u{n}}}" for n, t in C['units'].items()) + f"\n\n{{#📚 Alle {FN}-Blätter}}{{{B}}}", 'Start', '#0f1222')
so_t = f""" 1. **Üben – kein Code.** Plan und Blätter ausfüllen, am Handy oder am PC. Das Blatt zeigt sofort ✓ oder ✗. Nach 2 Fehlern kommt ein Tipp. Du gibst **nichts** in IServ ab. Das zählt als Mitarbeit.
2. **{LCNAME} – mit Code.** Am Ende jeder Einheit: {DAUER}, allein, Seite nicht verlassen. Am Ende siehst du sofort deine **Note** und bekommst einen **Code**.
3. **Code in IServ abgeben.** Immer in dieselbe Abgabe „{CT}“. Jeder neue Code kommt in eine **neue Zeile**, alte Codes bleiben stehen.

**Gut zu wissen:** Alles wird nur auf deinem Gerät gespeichert. Vielleicht wirst du für einen **{VT}** gelost. Dann gehst du in der nächsten Stunde zu {C['talk_who']} und gibst danach den **V-Code** in derselben IServ-Abgabe ab, auch in einer neuen Zeile."""
so = box('📖 So arbeitest du', vorlesen('So arbeitest du. Drei Schritte. ' + so_t) + '\n\n' + so_t, 'Start', '#0f1222')
liga = box('🏆 Großkirschig-Liga', f"""Auf den Arbeitsblättern sind kleine **Geheimnisse** versteckt. Wer eins findet, kann spielen und landet in der Bestenliste.

Echte Namen gibt es dort nicht, nur Spitznamen. Zählt **nicht** für die Note.

{{#🏆 Zur Liga}}{{{B}bestenliste.html}}""", 'Start', '#85144b')
paths = [col('🚀 START', [hallo, jump, so, liga], '#0f1222', 'Hier beginnst du. Lies „Hallo“ und tippe auf 🔊.', '1')]

for n, name in C['units'].items():
    c = COLS[(int(n) - 1) % len(COLS)]
    tid = f'{P}{n}01'
    plan_t = 'Dein Plan: Ziel wählen, Aufgaben abhaken, Rückblick.' if MODE == 'bes' else 'Dein Sprint: Ziel, Backlog, Burndown, Tagesnotiz und Rückblick. **Jede Woche weiter ausfüllen.**'
    out = [box('📋 Schritt 1 · Mein Plan (kein Code)', f"!#u{n}\n**Einheit {n}: {name}**\n\n{plan_t}\n\n{{#▶ Plan öffnen}}{{{B}{P}{n}00-1}}", 'Plan', c)]
    k = 2
    for i in range(1, n_sh + 1):
        s = f'{tid}-{i}'
        if s not in pages:
            continue
        out.append(box(f'📄 Schritt {k} · Blatt {i} (kein Code)', f"**{pages[s][-2]}**\n\n{{#▶ Blatt {i} öffnen}}{{{B}{s}}}\n\n✓ Fertig, wenn alle Aufgaben grün sind. Dann: im Plan abhaken. Du gibst nichts ab.", f'Einheit {n}'))
        k += 1
    out.append(box(f'✅ Schritt {k} · {LCNAME} (Code → IServ)', f"**Erst wenn alle Blätter fertig sind.** {DAUER}, allein, Seite nicht verlassen.\n\n{{#▶ {LCNAME} starten}}{{{B}{tid}-lc}}\n\nDanach: **Code** in IServ abgeben 👇\n\n{abgabe(tid)}", 'Lerncheck', '#15803d'))
    out.append(box(f'💬 Schritt {k + 1} · Rückblick (anonym)', "Wie lief die Einheit für dich? Tippe an – niemand sieht, wer was gewählt hat.\n\n<poll1-hide>\n😀 Lief gut\n😐 Ging so\n😟 War schwierig\n</poll1-hide>", 'Retro', '#475569'))
    paths.append(col(f'Einheit {n}: {name}', out, c, '⬇ Von oben nach unten arbeiten'))

paths.append(col('Für Lehrkräfte', [box('Hinweise', f"Eigene Aufgaben mit Seitenverweisen auf *{C['book']}*. Aus dem Buch wird nichts kopiert. {C.get('grundlage', '')}. Die Blätter speichern nur auf dem Gerät der Lernenden. Lösungen und Auswertung liegen nicht im Internet.\n\n**Rückblick-Umfragen:** Die Stimmen siehst nur du (Bearbeitungsmodus). Zum Schuljahresende in jeder Rückblick-Box zurücksetzen.", 'Lehrkräfte')], '#64748b'))
m = {"formatversion": 3, "format": "Edumaps map export. Documentation: https://www.edumaps.de/docs/json",
     "mapdata": {"title": f"{F} · {SHORT} – Startup NaSch13", "subtitle": "Nachhaltige Schülerfirma 13 der BBS II Wolfsburg · BBS II Wolfsburg Berufsbildende Schulen",
                 "tags": f"{FN} {SHORT} NaSch13 Scrum", "mapbg": C.get('color', '#f3f4f6'), "mapfont": "0", "mapformat": "0", "maptype": "0",
                 "flags": "0", "language": "de", "extras": None,
                 "mapmessage": f"👋 Fang links bei START an – oder tippe im Kasten „Zu meiner Einheit springen“ auf dein Thema. Wichtig: Die Blätter haben keinen Code. Einen Code gibt es nur im {LCNAME}."},
     "paths": paths}
assert len(m['mapdata']['mapmessage']) <= 500
out = R / 'edumap' / f"{C['repo']}.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
print(out, out.stat().st_size, sum(len(p['boxes']) for p in paths))
