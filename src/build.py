#!/usr/bin/env python3
"""NaSch13-Vorlage. Baut die öffentliche Seite (site/) und die Auswertung für die Lehrkraft (lehrkraft/).
Aufruf: python3 -I build.py   (aus beliebigem Ordner)
Die Lösungen landen NUR in lehrkraft/auswertung.html, nie in site/."""
import json, re, html, pathlib, io, random, hashlib
NOTEN_REDIRECT = '<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>Notenbuch</title><meta http-equiv="refresh" content="0; url=notenbuch.html"><link rel="canonical" href="notenbuch.html">\n</head><body style="font-family:system-ui,sans-serif;padding:2rem"><p>Die Notenseite heißt jetzt <a href="notenbuch.html">Notenbuch</a>. Du wirst weitergeleitet …</p>\n<script>location.replace(\'notenbuch.html\' + location.hash);</script></body></html>\n'


def norm_ans(v):
    v = v.lower()
    for a in '’‘`´': v = v.replace(a, "'")
    for a in '“”„': v = v.replace(a, '"')
    v = re.sub(r'\s+', ' ', v).strip()
    return re.sub(r'[.!?,;:]+$', '', v).strip()


def hash_keys(body, slug):
    def rep(m):
        tag = m.group(0)
        k = re.search(r'data-k="([^"]+)"', tag).group(1)
        ans = html.unescape(re.search(r'data-ans="([^"]*)"', tag).group(1)).split('|')
        hs = ','.join(hashlib.sha256(f'{slug}|{k}|{norm_ans(a)}'.encode()).hexdigest()[:12] for a in ans)
        return re.sub(r' data-ans="[^"]*"', f' data-h="{hs}"', tag)
    out = re.sub(r'<(?:input|select)[^>]*data-ans="[^"]*"[^>]*>', rep, body)
    assert 'data-ans' not in out, slug
    return out

import segno

OWNER = None  # aus config.json
CFG = __import__('json').loads((pathlib.Path(__file__).resolve().parent / 'config.json').read_text(encoding='utf-8'))
REPO = CFG['repo']
OWNER = CFG['owner']
FACH = CFG['fach']            # z. B. 'DEUTSCH' (Großbuchstaben, Schild oben)
FACH_N = CFG['fach_name']     # z. B. 'Deutsch'
ISERV_BASE = CFG.get('iserv_base', 'https://bbs2wob.de/iserv/exercise/show/')
ISERV_CODES = CFG.get('iserv_codes') or 0   # Nummer der EINEN Sammel-Abgabe je Fach und Klasse
CODES_T = f"{CFG['klasse']} · {FACH_N} · Lerncheck-Codes"   # Titel dieser Abgabe in IServ
PFX = CFG['pfx']
BASE = f'{OWNER}.github.io/{REPO}/'
SCHOOL = 'BBS II Wolfsburg Berufsbildende Schulen'
FIRM = 'Nachhaltige Schülerfirma 13 der BBS II Wolfsburg'

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
SITE = ROOT / 'site'
TEACH = ROOT / 'lehrkraft'
CONTENT = SRC / 'content'


def qr_svg(url):
    buf = io.BytesIO()
    segno.make(url, error='m').save(buf, kind='svg', scale=4, border=1, xmldecl=False, svgns=True, dark='#121417')
    return buf.getvalue().decode()


def meta(text):
    m = re.search(r'<!--meta(.*?)-->', text, re.S)
    d = {}
    for line in m.group(1).strip().splitlines():
        k, v = line.split(':', 1)
        d[k.strip()] = v.strip()
    return d, text[m.end():]


def shell(*, slug, code, title, sub, body, extra_head='', scripts='', book='', sdg='', footer_note=''):
    link = BASE + slug
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{CFG["fach"]} · {html.escape(code)} · {html.escape(title)} · NaSch13</title>
<link rel="stylesheet" href="assets/style.css">{extra_head}
</head><body data-sheet="{slug}"{' data-lang="de"' if CFG.get('lang') == 'de' else ''}>
<div class="wrap">
<header class="top">
  <img src="assets/logo-schule.png" alt="{SCHOOL}">
  <div class="mid"><span class="code">{html.escape(code)}</span><div class="subj">{CFG["fach"]}</div><div class="muted" style="font-size:.8rem;margin-top:.25rem">{html.escape(CFG["label"])}</div></div>
  <img class="nasch" src="assets/logo-nasch13.png" alt="{FIRM}">
</header>
<div class="hero">
  <div class="meta">{sub}</div>
  <h1>{html.escape(title)}</h1>
  <div class="print-only">Name: ______________________________ Klasse: ________ Datum: __________</div>
</div>
{body}
<footer class="foot">
  <div class="qr">{qr_svg('https://' + link)}</div>
  <div>
    <div class="kicker">Am Handy öffnen</div>
    <a class="link" href="https://{link}">{link}</a>
    <div class="src">{html.escape(book)}{' · ' if book else ''}Eigene Aufgaben mit Seitenverweisen auf „{CFG['book']}“; keine Inhalte aus dem Buch übernommen · {CFG.get('grundlage', '')}{' · ' if CFG.get('grundlage') else ''}Scrum nach „Scrum im Unterricht“ (Hopp Foundation) · {FIRM} · {SCHOOL}{footer_note}</div>
    {f'<div style="margin-top:.35rem"><span class="sdg">{html.escape(sdg)}</span></div>' if sdg else ''}
  </div>
</footer>
</div>
{scripts}
</body></html>
'''


SDGS = ['Keine Armut', 'Kein Hunger', 'Gesundheit und Wohlergehen', 'Hochwertige Bildung', 'Geschlechtergleichheit', 'Sauberes Wasser', 'Saubere Energie', 'Gute Arbeit und Wirtschaftswachstum', 'Industrie, Innovation, Infrastruktur', 'Weniger Ungleichheiten', 'Nachhaltige Städte', 'Nachhaltig konsumieren und produzieren', 'Klimaschutz', 'Leben unter Wasser', 'Leben an Land', 'Frieden und starke Institutionen', 'Partnerschaften']
SDG_OPTS = '<option></option>' + ''.join(f'<option>SDG {i} {n}</option>' for i, n in enumerate(SDGS, 1))

# ===== Ablauf-Kasten: Übungsblatt = kein Code · Lerncheck = Code → IServ =====
# Blätter geben keinen Code und werden nicht abgegeben (zählen als Mitarbeit).
# Nur der Lerncheck gibt einen Code, und nur der Code wird in IServ abgegeben.
FLOW_UNIT = 'Einheit'        # Abschnitt, an dessen Ende der Lerncheck kommt: Unit, Einheit oder Thema
FLOW_NAMES = {}        # Abschnitte mit eigenem Namen statt Nummer
FLOW_ALL = 'am Ende jeder Einheit'          # für die Übersicht


def flow_where(slug):
    """Wann kommt der nächste Lerncheck? Kurzer Text für Schritt 2 der Leiste."""
    n = slug[2]
    if FLOW_UNIT == 'Thema':
        if n == '0':
            return 'am Ende vom Scrum-Start'
        return 'am Ende von jedem Thema' if slug[3:5] == '00' else 'am Ende vom Thema'
    if n in FLOW_NAMES:
        return 'am Ende von ' + FLOW_NAMES[n]
    return f'am Ende von {FLOW_UNIT} {"1" if n == "0" else n}'


def flow_road(on, where=''):
    """Leiste mit 3 Schritten. on = Schritt, auf dem die Seite steht (0 = keiner)."""
    names = ('Üben', 'Lerncheck', 'Code')
    caps = ('Blätter: kein Code', where, 'in IServ abgeben')
    li = ''
    for i in (1, 2, 3):
        cls = ' class="on"' if i == on else ' class="ok"' if i < on else ''
        cap = ('jetzt in IServ abgeben' if i == 3 else 'Du bist hier') if i == on else '✓ fertig' if i < on else caps[i - 1]
        li += f'<li{cls}><i>{i}</i><b>{names[i - 1]}</b><span>{cap}</span></li>'
    return f'<ol class="road" aria-label="Ablauf in 3 Schritten">{li}</ol>'


def flow_box(kind, where=''):
    """kind: sheet = Übungsblatt, plan = Sprint-/Plan-Blatt, lc = Lerncheck (Start), lc-done = Code ist da, index = Übersicht"""
    if kind == 'lc':
        return ('<div class="flow lc"><div class="flow-h">🔑 Lerncheck – mit Code</div>'
                '<p>Am Ende siehst du <b>sofort deine Note</b>. Dann gibst du deinen <b>Code</b> in <b>IServ</b> ab, damit sie zählt.</p>' + flow_road(2) + '</div>')
    if kind == 'lc-done':
        return '<div class="flow lc">' + flow_road(3) + '</div>'
    if kind == 'index':
        return ('<div class="flow"><div class="flow-h">🧭 So läuft es</div>'
                '<p>Die Blätter gibst du <b>nicht</b> ab. Einen <b>Code</b> gibt es nur im Lerncheck.</p>' + flow_road(0, where) + '</div>')
    head, verb = ('🗓️ Plan-Blatt – kein Code', 'Hier planst du.') if kind == 'plan' else ('📝 Übungsblatt – kein Code', 'Hier übst du.')
    return (f'<div class="flow"><div class="flow-h">{head}</div>'
            f'<p>{verb} Du gibst <b>nichts</b> in IServ ab. Das Blatt zählt als Mitarbeit.</p>' + flow_road(1, where) + '</div>')


FLOW_END = ('<div class="flow end no-print"><div class="flow-h">✅ Fertig?</div>'
            '<p>Dieses Blatt gibst du <b>nicht</b> ab. Hier gibt es <b>keinen Code</b>. Den Code bekommst du erst im Lerncheck.</p></div>')


LC_TAG = ' <span class="tag green">🔑 mit Code</span>'


# ===== „So geht's“-Zeile je Aufgabe (Lernende lesen lange Texte nicht) =====
# Die Zeile entsteht beim Bauen automatisch aus den Feldern der Aufgabe; kein Aufgabentext wird geändert:
#   Auswahlfeld = auswählen · Textfeld = schreiben · Kästchen = antippen · Zahl · Audio/Video · Kürzel der Lehrkraft
# und sie sagt, ob und wann ✓ oder ✗ kommt (passend zu check.js). Alle Texte stehen hier oben.
# Dazu: leeres Auswahlfeld zeigt „wählen …“, leeres Textfeld die Mindest-Wörter der Selbstkontrolle.
HOW_CHIPS = {
    'read': '📖 Lesen',
    'listen': '🎧 Anhören',
    'watch': '🎬 Video ansehen',
    'sel': '👆 Auswählen',
    'write': '✏️ Schreiben',
    'num': '🔢 Zahl eintragen',
    'tick': '☑️ Kästchen antippen',
    'kz': '🙋 Zeigen und Kürzel holen',
    'only': '📖 Nur lesen',
}
HOW_FB = {'now': 'kommt sofort', 'after': 'kommt nach dem Schreiben', 'each': 'kommt nach jeder Antwort'}
HOW_MARKS = '<i class="y">✓</i> oder <i class="x">✗</i> '
HOW_READ = ('lies', 'lese', 'read')          # erstes Verb der Aufgabe: erst lesen
HOW_SEL_PH = 'wählen …'                        # steht im leeren Auswahlfeld
HOW_MIN_PH = 'mindestens {n} Wörter'           # steht im leeren Textfeld, wenn die Selbstkontrolle so viele Wörter verlangt
HOW_MIN_FROM = 3
HOW_DIV = re.compile(r'<div\b[^>]*>|</div>', re.I)
HOW_FIELD = re.compile(r'<(select|textarea|input)\b([^>]*)>', re.I)


def how_cards(body):
    """(start, ende) aller Karten der obersten Ebene; Info-Kästen in einer Karte zählen nicht."""
    out, depth, cur = [], 0, None
    for m in HOW_DIV.finditer(body):
        if m.group(0).startswith('</'):
            depth -= 1
            if cur is not None and depth == cur[1]:
                out.append((cur[0], m.end()))
                cur = None
        else:
            if cur is None and re.match(r'<div class="card\b', m.group(0)):
                cur = (m.start(), depth)
            depth += 1
    return out


def how_line(card, ern=False):
    """Zeile für eine nummerierte Aufgaben-Karte; '' für alles andere (Mission, Mini-Board, Fertig-Liste)."""
    if not re.search(r'<h2>\s*<span class="n">', card):
        return ''
    kinds, fb_sel, fb_txt = {}, False, False
    for m in HOW_FIELD.finditer(card):
        tag, a = m.group(1).lower(), m.group(2)
        typ = (re.search(r'\btype="(\w+)"', a) or [0, 'text'])[1] if tag == 'input' else tag
        k = (re.search(r'data-k="([^"]*)"', a) or [0, ''])[1]
        fixed = 'data-ans=' in a or 'data-h=' in a
        if typ == 'checkbox':
            kind = 'tick'
        elif typ in ('number', 'time'):
            kind = 'num'
        elif typ == 'select':
            kind = 'sel'
            fb_sel = fb_sel or fixed
        elif typ in ('text', 'textarea'):
            if k.startswith('kz'):
                kind = 'kz'
            else:
                kind = 'write'
                if ern:      # Ernährung (eigene check.js): große Textfelder immer, kleine nur mit Fachbegriffen
                    skip = re.match(r'(pass|p\d|bd|ziel|freu)', k) or re.search(r'class="[^"]*\bpp\b', a)
                    fb_txt = fb_txt or (not skip and (typ == 'textarea' or 'data-terms=' in a))
                else:
                    fb_txt = fb_txt or fixed or 'data-min=' in a
        else:
            continue
        kinds.setdefault(kind, m.start())
    for m in re.finditer(r'<p class="audio\b[^>]*>(.*?)</p>', card, re.S):
        kinds.setdefault('watch' if '🎬' in m.group(1) else 'listen', -1)
    verb = re.search(r'<span class="verb">\s*(\w+)', card)
    read = bool(verb) and verb.group(1).lower() in HOW_READ
    if not kinds:
        if not read:
            return ''
        kinds['only'] = 0
    elif read:
        kinds['read'] = -2
    if 'kz' in kinds:
        kinds['kz'] = len(card)       # das Kürzel kommt immer zum Schluss
    chips = ''.join(f'<span>{HOW_CHIPS[k]}</span>' for k in sorted(kinds, key=kinds.get))
    fb = HOW_FB['each' if fb_sel and fb_txt else 'after' if fb_txt else 'now'] if fb_sel or fb_txt else ''
    return f'<div class="how no-print"><b>So geht\'s:</b>{chips}' + (f'<span class="fbk">{HOW_MARKS}{fb}</span>' if fb else '') + '</div>'


def how_fields(body):
    """Leeres Auswahlfeld zeigt „wählen …“, leeres Textfeld die Mindest-Wörter der Selbstkontrolle."""
    body = body.replace('<option></option>', f'<option value="">{HOW_SEL_PH}</option>')

    def ph(m):
        tag, a = m.group(1).lower(), m.group(2)
        if tag == 'select' or 'placeholder=' in a or (tag == 'input' and 'type="text"' not in a):
            return m.group(0)
        n = re.search(r'data-min="(\d+)"', a)
        if not n or int(n.group(1)) < HOW_MIN_FROM:
            return m.group(0)
        return f'<{m.group(1)}{a} data-minph placeholder="{HOW_MIN_PH.format(n=n.group(1))}">'
    return HOW_FIELD.sub(ph, body)


def how_hints(body, ern=False):
    """Setzt in jede Aufgaben-Karte die Zeile „So geht's“ (unter die Aufgabenstellung) und die Feld-Hinweise."""
    out, pos = [], 0
    for a, b in how_cards(body):
        card = body[a:b]
        line = how_line(card, ern)
        if line:
            m = re.search(r'</h2>(\s*<p\b(?![^>]*class="audio)[^>]*>.*?</p>)?', card, re.S)
            card = card[:m.end()] + '\n  ' + line + card[m.end():]
        out.append(body[pos:a] + card)
        pos = b
    return how_fields(''.join(out) + body[pos:])


SHEET_BTNS = '''<div class="btns no-print">
  <button class="btn" type="button" data-print>🖨️ Print / save as PDF</button>
  <button class="btn ghost" type="button" data-reset>Start again</button>
</div>
<p class="muted no-print" style="font-size:.85rem">Your answers are saved only on this device. · Deine Eingaben bleiben nur auf diesem Gerät gespeichert.</p>
<div class="modal" id="reset-modal"><div class="box"><p><b>Alles löschen und neu anfangen?</b></p><p class="muted">Deine Eingaben auf diesem Blatt gehen verloren.</p>
<div class="btns"><button class="btn ghost" data-no type="button">Abbrechen</button><button class="btn" data-yes type="button">Ja, löschen</button></div></div></div>'''


if CFG.get('lang') == 'de':
    SHEET_BTNS = SHEET_BTNS.replace('🖨️ Print / save as PDF', '🖨️ Drucken / als PDF speichern').replace('>Start again<', '>Neu anfangen<').replace('Your answers are saved only on this device. · ', '')
VIDEOS = json.loads((SRC / 'videos.json').read_text(encoding='utf-8')) if (SRC / 'videos.json').exists() else {}


KIRSCHE = f'<script>window.NASCH_FACH={json.dumps(CFG["fach_name"])};</script><script src="assets/kirsche.js" defer></script>'   # Kirsch-Arcade (Easter Eggs, Liga), zählt nie für die Note


def build_sheet(src: pathlib.Path):
    m, body = meta(src.read_text(encoding='utf-8'))
    if '<div class="tw">' not in body:
        body = body.replace('<table class="t"', '<div class="tw"><table class="t"').replace('</table>', '</table></div>')
    body = re.sub(r'<select data-k="(\w+)" class="sdgsel"></select>', lambda mm: f'<select data-k="{mm.group(1)}">' + SDG_OPTS + '</select>', body)
    slug = src.stem                      # z. B. hw102-1
    vids = VIDEOS.get(slug, [])
    if vids:
        cards = ''.join(f'<div class="card video"><div class="kicker">Zum Anschauen und Anhören</div><p><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(t)}</a></p><p class="muted">{html.escape(n or "Öffnet MERLIN. Melde dich mit deinem Schulkonto über moin.schule an.")}</p></div>' for t, u, n in vids)
        i = body.find('<div class="card goal">')
        j = body.find('</div>', body.find('</p>', i)) + 6 if i >= 0 else 0
        body = body[:j] + cards + body[j:]
    code = CFG['codepfx'] + slug[2] + ' · ' + ('Start' if slug[2] == '0' else m['blatt'].split('·')[0].strip())
    sub = f'<span class="tag">{html.escape(m["lf"])}</span><span class="tag green">{html.escape(m["blatt"])}</span>'
    body = how_hints(body)
    body = hash_keys(body, slug)
    js = '<script src="assets/blatt.js"></script><script src="assets/check.js"></script>' + KIRSCHE + ('<script src="assets/burndown.js"></script>' if 'bd-chart' in body or 'psum' in body else '')
    page = shell(slug=slug, code=code, title=m['title'], sub=sub, body=flow_box('plan' if slug[3:5] == '00' else 'sheet', flow_where(slug)) + body + FLOW_END + SHEET_BTNS,
                 scripts=js, book=m.get('book', ''), sdg=m.get('sdg', ''))
    (SITE / f'{slug}.html').write_text(page, encoding='utf-8')
    return slug, m


TALK_WHO = CFG['talk_who']   # zu wem man für den Kurzvortrag geht
TALK_PCT = CFG.get('talk_pct', 17)   # etwa 1 von 6; Wahrscheinlichkeit für ein Vortrags-Los in Prozent (Seite verlassen / unter 3 Min. = immer)
NOTE_KEY = [92, 81, 67, 50, 30]   # Note 1–5 ab … Prozent (IHK), darunter 6


def js_round(x):
    import math
    return int(math.floor(x + 0.5))


def chk_hash(*parts):
    return hashlib.sha256('|'.join(str(x) for x in parts).encode('utf-8')).hexdigest()[:10]


def num_combos(params):
    import itertools
    keys = sorted(params)
    for vals in itertools.product(*(params[k] for k in keys)):
        yield dict(zip(keys, vals))


def num_answer(q, p):
    return js_round(eval(q['answer'].replace('Math.pow', 'pow'), {'pow': pow, '__builtins__': {}}, dict(p)))


def public_test(t):
    """Öffentliche Testdatei: keine Lösungen im Klartext, nur Prüf-Hashes (Sofort-Note, Notenseite)."""
    t.update(talkWho=TALK_WHO, talkPct=TALK_PCT, noteKey=NOTE_KEY)
    q = []
    for qi, x in enumerate(t['questions']):
        y = {k: v for k, v in x.items() if k not in ('correct', 'answer')}
        if x['type'] == 'mc':
            y['c'] = chk_hash(t['prefix'], qi, x['correct'])
        else:
            y['c'] = sorted({chk_hash(t['prefix'], qi, ','.join(f'{k}={p[k]}' for k in sorted(p)), num_answer(x, p)) for p in num_combos(x['params'])})
        q.append(y)
    return {k: v for k, v in t.items() if k != 'questions'} | {'questions': q}


LC_BODY = '''
<section data-view="start">
  {flow}
  <div class="card mission"><div class="kicker">So läuft der Lerncheck</div>
    <p>Du bekommst <b>{n} Fragen</b> und hast <b>{min} Minuten</b>. Jede Person hat andere Fragen in anderer Reihenfolge.</p>
    <p>Bleib auf dieser Seite. Wenn du die Seite verlässt (andere App, Suche, KI), wird das gezählt.</p>
    <p>Am Ende bekommst du einen <b>Code</b>. Den gibst du in der IServ-Abgabe „{iserv_title}“ ab. Dort sammelst du alle Codes, jeden in einer neuen Zeile. Die Seite zeigt dir danach Schritt für Schritt, wie das geht.</p><p>Deine <b>Note siehst du sofort</b> am Ende. Manchmal wird ein <b>Kurzvortrag</b> (2 Minuten) ausgelost. Das zeigt dir die Seite auch sofort.</p></div>
  <div class="card">
    <label class="f" for="name">Vor- und Nachname</label><input type="text" id="name" autocomplete="name">
    <label class="f" for="klasse">Klasse</label><input type="text" id="klasse">
    <label class="check" style="margin-top:.6rem"><input type="checkbox" id="rules"><span>Ich arbeite allein, ohne Hilfe und ohne andere Apps.</span></label>
    <div class="warn" id="start-err" style="background:none;border:0;padding:0;margin:.3rem 0"></div>
    <div class="btns"><button class="btn blue" id="start-btn" type="button">Lerncheck starten</button></div>
  </div>
</section>
<section data-view="test" hidden>
  <div class="timer"><span>⏱ <span id="clock"></span></span><span id="answered"></span></div>
  <div class="warn" id="leaves" hidden>⚠️ Du hast die Seite <span id="leaves-n"></span>× verlassen. Das sieht deine Lehrkraft.</div>
  <div id="questions"></div>
  <div class="btns"><button class="btn green" id="submit-btn" type="button">Abgeben</button></div>
</section>
<section data-view="done" hidden>
  {flow_done}
  <div id="result"></div>
  <div class="card"><div class="kicker">Jetzt noch: Code bei IServ abgeben</div>
    <p>Damit deine Note zählt, gibst du deinen <b>Code bei IServ</b> ab. Das dauert 1 Minute.</p>
    <p id="code-name" class="muted"></p>
    <div class="bigcode" id="code"></div>
  </div>
  <div class="card steps">
    <div class="kicker">So gibst du ab – Schritt für Schritt</div>
    <div class="step"><div class="num">1</div><div><b>Code kopieren.</b> Tippe auf den blauen Knopf. Dein Name und dein Code sind jetzt kopiert.
      <button class="btn blue big" id="copy" type="button" style="margin-top:.5rem">📋 Name und Code kopieren</button>
      <small class="muted">Klappt nicht? Mach ein Foto vom Code und schreib ihn später ab.</small></div></div>
    <div class="step"><div class="num">2</div><div><b>IServ-Aufgabe öffnen.</b> Tippe auf den Knopf. Wenn IServ fragt: mit deinem Schulkonto anmelden.
      <a class="btn big" id="iserv-link" href="{iserv}" target="_blank" rel="noopener" style="margin-top:.5rem">➜ IServ-Aufgabe „{iserv_title}“ öffnen</a>
      <small class="muted">Oder selbst: IServ-App → <b>Aufgaben</b> → „{iserv_title}“.</small></div></div>
    <div class="step"><div class="num">3</div><div><b>Code einfügen.</b> Scrolle nach unten zu <b>„Abgabe“</b>. Tippe lange in das Textfeld und wähle <b>„Einfügen“</b>.<br><b>Steht da schon ein Code?</b> Dann tippe ans Ende, mach eine <b>neue Zeile</b> und füge dort ein. <b>Alte Codes nicht löschen.</b> Alle Lernchecks kommen in diese eine Abgabe.
      <div class="phone" aria-hidden="true"><div class="bar">IServ · Aufgaben</div><div class="box"><b>Abgabe</b><div class="field hl">Mia Muster · {prefix}-8Y4G-4G8B-…</div><span class="pop">Einfügen</span></div></div></div></div>
    <div class="step"><div class="num">4</div><div><b>Abgeben.</b> Tippe auf <b>„Abgeben“</b> und bestätige. Fertig ist es erst, wenn IServ die Abgabe anzeigt.
      <div class="phone" aria-hidden="true"><div class="bar">IServ · Aufgaben</div><div class="box"><b>Abgabe</b><div class="field">Mia Muster · {prefix}-8Y4G-4G8B-…</div><span class="pbtn hl">Abgeben</span></div></div>
      <small class="muted">Die Bilder sind vereinfacht. Bei dir sieht IServ ähnlich aus.</small></div></div>
    <div class="step"><div class="num">✓</div><div><b>Kontrolle:</b> Zeig deiner Lehrkraft kurz den Bildschirm mit „abgegeben“.</div></div>
  </div>
  <div id="fb-out"></div>
</section>
<div class="modal" id="submit-modal"><div class="box"><p><b>Jetzt abgeben?</b></p><p class="muted" id="submit-info"></p>
<div class="btns"><button class="btn ghost" id="submit-no" type="button">Weiter bearbeiten</button><button class="btn green" id="submit-yes" type="button">Ja, abgeben</button></div></div></div>
'''


def scramble(t):
    # Optionen fest, aber unvorhersehbar mischen, damit die richtige Antwort nicht immer an Stelle 0 steht
    for q in t['questions']:
        if q['type'] != 'mc':
            continue
        rng = random.Random(hashlib.sha256((t['prefix'] + q['q']).encode()).hexdigest())
        order = list(range(len(q['options'])))
        rng.shuffle(order)
        q['correct'] = order.index(q['correct'])
        q['options'] = [q['options'][i] for i in order]
    return t


def build_test(src: pathlib.Path):
    t = scramble(json.loads(src.read_text(encoding='utf-8')))
    t['iservTitle'] = CODES_T
    if ISERV_CODES:
        t['iserv'] = f'{ISERV_BASE}{ISERV_CODES}'
    slug = src.stem.replace('-test', '-lc')   # en101-lc
    (SITE / 'assets' / 'tests').mkdir(parents=True, exist_ok=True)
    (SITE / 'assets' / 'tests' / f'{t["prefix"]}.js').write_text(
        'window.NASCH_TEST=' + json.dumps(public_test(t), ensure_ascii=False) + ';', encoding='utf-8')
    body = LC_BODY.format(flow=flow_box('lc'), flow_done=flow_box('lc-done'), n=t['nMc'] + t['nNum'], min=t['minutes'], prefix=t['prefix'], iserv=t.get('iserv', ISERV_BASE.rsplit('/show/', 1)[0]), iserv_title=html.escape(t.get('iservTitle', 'Lerncheck-Codes ' + t['title'].replace('Lerncheck ', ''))))
    sub = f'<span class="tag">{html.escape(t["lf"])}</span><span class="tag green">Lerncheck</span>'
    page = shell(slug=slug, code=t['id'] + ' · Lerncheck', title=t['title'], sub=sub, body=body,
                 scripts=f'<script src="assets/core.js"></script><script src="assets/tests/{t["prefix"]}.js"></script><script src="assets/lerncheck.js"></script>',
                 book=t.get('book', ''))
    (SITE / f'{slug}.html').write_text(page, encoding='utf-8')
    return slug, t


VTXT = ('Du sprichst <b>1 Minute</b>, etwa eine halbe Minute pro Thema. Du darfst einen Zettel mit 5 Stichworten benutzen. Einfache Sätze reichen!' if CFG['vortrag'] == 60 else 'Du hältst einen <b>Kurzvortrag von 2 Minuten</b>, etwa 1 Minute pro Thema. Sprich frei, du darfst 3 Stichworte pro Thema benutzen.')
VTIME = '1:00' if CFG['vortrag'] == 60 else '2:00'
VLEN = '1 Minute' if CFG['vortrag'] == 60 else '2 Minuten'
VTITLE = 'Mini-Vortrag' if CFG['vortrag'] == 60 else 'Kurzvortrag'
IDX_NOTE = {'bfs': 'Pro Einheit: Sprint-Blatt, 3 Blätter, Lerncheck.', 'be': 'Pro Einheit: Sprint-Blatt, 2 Blätter, Lerncheck.', 'bes': 'Pro Einheit: Plan, 1 Blatt, Mini-Lerncheck.'}[CFG['mode']]
VORTRAG_BODY = '''
<div class="card" id="v-empty" hidden><p>Diese Seite öffnet sich über deinen <b>Lerncheck</b>: Wenn ein Kurzvortrag ausgelost wurde, tippst du dort auf „Vortragskarte öffnen“.</p></div>
<section id="v-card" hidden>
  <div class="card mission"><div class="kicker">Deine Vortragskarte</div>
    <p><b id="v-name"></b> · <span id="v-test"></span></p>
    <p>{VTXT} Die Lehrkraft fragt nichts, sie hört nur zu und hakt ab.</p></div>
  <div class="card"><h2><span class="n">1</span> <span id="v-t1"></span></h2><p class="muted">Erkläre das Thema mit eigenen Worten und einem Beispiel aus deinem Alltag.</p></div>
  <div class="card proof"><h2><span class="n">2</span> <span id="v-t2"></span></h2><p class="muted">Erzähle, was das Thema mit unserer nachhaltigen Schülerfirma NaSch13 zu tun hat. Nimm ein echtes Beispiel.</p></div>
  <div class="card no-print"><div class="kicker">So bereitest du dich vor</div>
    <label class="check"><input type="checkbox"><span>Schau in deine Blätter und ins Buch.</span></label>
    <label class="check"><input type="checkbox"><span>Schreib dir 3 Stichworte pro Thema auf einen Zettel.</span></label>
    <label class="check"><input type="checkbox"><span>Übe einmal laut mit dem Timer.</span></label>
    <div class="timer"><span id="v-timer">{VTIME}</span><button class="btn" id="v-go" type="button">Timer starten</button></div></div>
  <div class="btns no-print"><button class="btn ghost" id="v-teach" type="button">Für die Lehrkraft: Vortrag bewerten</button></div>
  <div class="card" id="v-rate" hidden><div class="kicker">Für die Lehrkraft</div>
    <p>Hake jeden Kernpunkt ab, den die Person <b>von sich aus</b> genannt und verständlich erklärt hat.</p>
    <div id="v-checks"></div><p id="v-count"></p>
    <label class="f">Dein Kürzel</label><input type="text" id="v-kz" placeholder="z. B. Lsa" autocapitalize="characters">
    <label class="f">Unterschrift mit dem Finger</label><canvas id="v-sign" class="sign"></canvas>
    <div class="btns no-print"><button class="btn ghost" id="v-clear" type="button">Unterschrift löschen</button><button class="btn green" id="v-done" type="button">Fertig: Vortragscode erzeugen</button></div>
    <p class="no" id="v-msg"></p></div>
  <div class="card done" id="v-out" hidden><div class="kicker">Ergebnis</div>
    <p id="v-res"></p><p>Vortragscode:</p><p class="bigcode" id="v-code"></p>
    <img id="v-sigimg" class="sigimg" alt="Unterschrift">
    <p class="no-print"><b>Letzter Schritt:</b> Kopiere den Vortragscode und gib ihn in IServ in derselben Abgabe <b>„{CODES_T}“</b> ab, in einer <b>neuen Zeile</b> unter deinen Codes. Dein Lerncheck zeigt jetzt „bestätigt“.</p>
    <div class="btns no-print"><button class="btn blue" id="v-copy" type="button">📋 Vortragscode kopieren</button><button class="btn ghost" id="v-print" type="button">🖨 Als PDF speichern</button></div></div>
</section>
'''.replace('{VTXT}', VTXT).replace('{VTIME}', VTIME).replace('{CODES_T}', html.escape(CODES_T))


def build_vortrag():
    page = shell(slug='vortrag', code='Kurzvortrag', title=VTITLE + ' zum Lerncheck ' + FACH_N, sub=f'<span class="tag green">{VLEN}</span>', body=VORTRAG_BODY,
                 scripts='<script src="assets/core.js"></script><script src="assets/vortrag.js"></script>')
    (SITE / 'vortrag.html').write_text(page, encoding='utf-8')


def build_index(items):
    groups = [('0', 'Start: So arbeiten wir', 'Hier fängst du an.')] + [(str(n), f'Einheit {n} · {t}', '') for n, t in CFG['units'].items()]
    body = f'<div class="card mission"><div class="kicker">{FIRM}</div><p><b>{FACH}</b> für {html.escape(CFG["label"])}: Arbeitsblätter und Lernchecks mit Seitenverweisen auf das Buch <i>{html.escape(CFG["bookshort"])}</i> . Deine Lehrkraft sagt dir, welches Blatt dran ist. Alles läuft am Handy und lässt sich drucken.</p><p class="muted">{IDX_NOTE}</p></div>'
    body += flow_box('index', FLOW_ALL)
    for g, title, note in groups:
        its = [i for i in items if i[0][2] == g]
        if not its:
            continue
        rows = ''.join(f'<div class="check"><span class="code">{html.escape(c)}</span><span><a href="{s}">{html.escape(ti)}</a>{LC_TAG if s.endswith("-lc") else ""}<br><small class="link">{BASE}{s}</small></span></div>' for s, c, ti in its)
        body += f'<div class="card"><h2>{html.escape(title)}</h2>{"<p class=muted>" + note + "</p>" if note else ""}{rows}</div>'
    page = shell(slug='', code='Übersicht', title=CFG['title'], sub=f'<span class="tag">{FACH}</span><span class="tag green">{CFG["schuljahr"]}</span>', body=body, scripts=KIRSCHE)
    (SITE / 'index.html').write_text(page, encoding='utf-8')


def build_teacher(tests):
    tpl = (SRC / 'auswertung.template.html').read_text(encoding='utf-8')
    core = (SRC / 'core.js').read_text(encoding='utf-8')
    data = json.dumps({t['prefix']: t for t in tests}, ensure_ascii=False)
    qr = (SRC / 'vendor' / 'qrcode.js').read_text(encoding='utf-8')
    out = tpl.replace('/*QR*/', qr).replace('/*BASE*/', BASE).replace('/*CORE*/', core).replace('/*TESTS*/', 'window.NASCH_TESTS=' + data + ';')
    TEACH.mkdir(exist_ok=True)
    (TEACH / 'auswertung.html').write_text(out, encoding='utf-8')
    pub = json.dumps({t['prefix']: public_test(t) for t in tests}, ensure_ascii=False)
    noten = tpl.replace('/*QR*/', qr).replace('/*BASE*/', BASE).replace('/*CORE*/', core).replace('/*TESTS*/', 'window.NASCH_TESTS=' + pub + ';')
    assert '"correct"' not in noten and '"answer"' not in noten
    noten = noten.replace('<head>', '<head><meta name="robots" content="noindex">', 1).replace('Nur für Lehrkräfte. Diese Datei enthält die Lösungen und gehört nicht ins Internet.', 'Notenseite für Lehrkräfte. Sie enthält keine Lösungen. Namen und Codes bleiben nur in diesem Browser.').replace('Lerncheck-Auswertung und Noten', 'Notenliste Lerncheck')
    # noten.html leitet nur zum Notenbuch weiter.
    (SITE / 'noten.html').write_text(NOTEN_REDIRECT, encoding='utf-8')


def build_notenbuch():
    """Notenbuch für dieses Fach: liest die Testdateien aus site/assets/tests, Daten nur im Browser der Lehrkraft."""
    order = []
    for f in (SITE / 'assets' / 'tests').glob('*.js'):
        x = f.read_text(encoding='utf-8'); t = json.loads(x[x.index('=') + 1:].rstrip().rstrip(';'))
        order.append((t['id'], t['prefix']))
    order.sort(key=lambda x: [int(n) if n.isdigit() else n for n in re.split(r'(\d+)', x[0])])
    man = [dict(repo=REPO, fach=FACH_N, bg=CFG['short'], klassen=CFG['klassen'], farbe=CFG['farbe'], soft=CFG['color'], tests=[p for _, p in order])]
    tpl = (SRC / 'notenbuch.template.html').read_text(encoding='utf-8')
    page = (tpl.replace('/*MANIFEST*/', json.dumps(man, ensure_ascii=False)).replace('/*TESTBASE*/', json.dumps('/'))
            .replace('/*NBTITLE*/', f'Notenbuch {FACH_N}').replace('/*NBSUB*/', f'Lernchecks {FACH_N} {CFG["short"]}')
            .replace('/*LSKEY*/', json.dumps(f'nasch13:notenbuch:{REPO}')).replace('/*KUERZEL*/', json.dumps(CFG['kuerzel'])))
    (SITE / 'notenbuch.html').write_text(page, encoding='utf-8')


def set_liga():
    """Liga-Adresse, feste Plätze und Rang aus config.json oben in site/assets/kirsche.js eintragen."""
    f = SITE / 'assets' / 'kirsche.js'
    s = f.read_text(encoding='utf-8')
    s = re.sub(r"^  var API = '[^']*';", "  var API = " + json.dumps(CFG.get('liga_api', '')).replace('"', "'") + ";", s, count=1, flags=re.M)
    s = re.sub(r"^  var JEDI = \[[^\]]*\];", "  var JEDI = " + json.dumps(CFG.get('jedi', []), ensure_ascii=False).replace('"', "'") + ";", s, count=1, flags=re.M)
    s = re.sub(r"^  var JEDI_RANG = '[^']*';", "  var JEDI_RANG = " + json.dumps(CFG.get('jedi_rang', 'Großkirsch-Jedi'), ensure_ascii=False).replace('"', "'") + ";", s, count=1, flags=re.M)
    f.write_text(s, encoding='utf-8')


def main():
    (SITE / 'assets').mkdir(parents=True, exist_ok=True)
    (SITE / 'assets' / 'core.js').write_text((SRC / 'core.js').read_text(encoding='utf-8'), encoding='utf-8')
    (SITE / 'assets' / 'check.js').write_text((SRC / 'check.js').read_text(encoding='utf-8'), encoding='utf-8')
    items, tests = [], []
    for f in sorted(CONTENT.glob(PFX + '*.html')):
        slug, m = build_sheet(f)
        items.append((slug, CFG['codepfx'] + slug[2] + ' · ' + ('Start' if slug[2] == '0' else m['blatt'].split('·')[0].strip()), m['title']))
    for f in sorted(CONTENT.glob(PFX + '*-test.json')):
        slug, t = build_test(f)
        tests.append(t)
        items.append((slug, t['id'], t['title']))
    items.sort()
    build_index(items)
    build_vortrag()
    build_teacher(tests)
    build_notenbuch()
    set_liga()
    (SITE / '.nojekyll').write_text('')
    print('ok:', [i[0] for i in items])


if __name__ == '__main__':
    main()
