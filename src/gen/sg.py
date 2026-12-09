"""Generator (NaSch13-Vorlage) für Blätter (content/<pfx>XYY-n.html) und Lerncheck-JSON.
Aufruf: python3 -I gen/run.py  (schreibt nach content/). Config: src/config.json.
Feste Antworten stehen als data-ans im content/ – build.py macht daraus Hashes (data-h). Lösungen nie öffentlich."""
import json, pathlib, re, html as H
CONTENT = pathlib.Path(__file__).resolve().parent.parent / 'content'
CFG = json.loads((CONTENT.parent / 'config.json').read_text(encoding='utf-8'))
PFX, SHORT, BK, CP = CFG['pfx'], CFG['short'], CFG['bookshort'], CFG['codepfx']
UNITS = {int(k): v for k, v in CFG['units'].items()}
PAGES = {int(k): v for k, v in CFG['pages'].items()}
FACH, FN = CFG['fach'], CFG['fach_name']
LFN = {0: f'{FACH} · Start'} | {n: f'{FACH} · Einheit {n} · {t}' for n, t in UNITS.items()}
STATE = '<span class="state"><button data-s="0">Offen</button><button data-s="1">In Arbeit</button><button data-s="2">Erledigt</button></span>'
TIP = {}

class K:
    def __init__(s): s.i = 0
    def __call__(s, p='f'):
        s.i += 1; return f'{p}{s.i}'

def _a(ans=None, mn=0, terms=''):
    out = ''
    if ans: out += f' data-ans="{H.escape(ans if isinstance(ans, str) else "|".join(ans), quote=True)}"'
    if mn: out += f' data-min="{mn}"'
    if terms: out += f' data-terms="{H.escape(terms, quote=True)}"'
    return out
def ta(label, ph='', mn=0, terms=''):
    """Freitext: mn = Mindestwörter, terms = Pflichtbegriffe (Gruppen mit ;, Alternativen mit |)"""
    return lambda k: f'<label class="f">{label}</label>\n  <textarea data-k="{k()}"{_a(None, mn, terms)}' + (f' placeholder="{ph}"' if ph else '') + '></textarea>'
def inp(label, ph='', ans=None, mn=0, terms=''):
    return lambda k: f'<label class="f">{label}</label>\n  <input type="text" data-k="{k()}"{_a(ans, mn, terms)}' + (f' placeholder="{ph}"' if ph else '') + '>'
def sel(label, opts, ok=0):
    """opts[ok] ist richtig (None = keine Kontrolle); Anzeige alphabetisch"""
    o = ''.join(f'<option>{x}</option>' for x in (sorted(opts, key=str.lower) if ok is not None else opts))
    return lambda k: f'<label class="f">{label}</label>\n  <select data-k="{k()}"{_a(opts[ok] if ok is not None else None)}><option></option>{o}</select>'
def chk(label):
    return lambda k: f'<label class="check"><input type="checkbox" data-k="{k()}"><span>{label}</span></label>'
def p(text):
    return lambda k: f'<p>{text}</p>'
def raw(s):
    return lambda k: s
def info(title, text):
    """Infokasten (eigener Text)"""
    return raw(f'<div class="card" style="background:#f8fafc;margin:.4rem 0"><b>{title}</b><br>{text}</div>')
def rule(rows, head=('Das gilt', 'Beispiel')):
    return raw('<div class="tw"><table class="t"><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>')
def assign(rows, opts, head=('Beispiel', 'Gehört zu'), check=True):
    """opts[i] ist die richtige Antwort zu rows[i]; Auswahl alphabetisch und ohne Doppelte"""
    o = ''.join(f'<option>{x}</option>' for x in sorted(set(opts), key=str.lower))
    ans = list(opts) if check else [None] * len(rows)
    def f(k):
        r = ''.join(f'\n    <tr><td>{x}</td><td><select data-k="{k()}"{_a(a)}><option></option>{o}</select></td></tr>' for x, a in zip(rows, ans))
        return f'<table class="t">\n    <tr><th>{head[0]}</th><th>{head[1]}</th></tr>{r}\n  </table>'
    return f
def tf(rows, ans):
    """Richtig/falsch: ans = Liste aus 'richtig'/'falsch'"""
    assert set(ans) <= {'richtig', 'falsch'}, ans
    return assign(rows, ans, ('Aussage', 'Richtig oder falsch?'))
def grid(head, rows, ans=None, mn=0, area=False):
    """Tabelle: erste Spalte gegeben; ans je Zeile: 'a|b' feste Antwort, '~w1|w2;w3' Pflichtbegriffe, None = Freitext mit mn Wörtern"""
    def cell(k, a=None):
        at = _a(None, 1, a[1:]) if a and a.startswith('~') else _a(a, 0 if a else mn)
        return f'<textarea data-k="{k()}"{at}></textarea>' if area else f'<input type="text" data-k="{k()}"{at}>'
    def f(k):
        th = ''.join(f'<th>{h}</th>' for h in head)
        out = []
        for i, r in enumerate(rows):
            a = ans[i] if ans else None
            a = a if isinstance(a, (list, tuple)) else [a] * (len(head) - 1)
            out.append(f'<tr><td>{r}</td>' + ''.join(f'<td>{cell(k, a[j])}</td>' for j in range(len(head) - 1)) + '</tr>')
        return f'<table class="t">\n    <tr>{th}</tr>\n    ' + '\n    '.join(out) + '\n  </table>'
    return f
def kuerzel(label='Bestätigt von (Kürzel der Lehrkraft)'):
    return lambda k: f'<label class="f">{label}</label>\n  <input type="text" data-k="{k("kz")}" placeholder="Kürzel">'
def V(w):
    return f'<span class="verb">{w}</span>'

def task(h, intro, *fields, cls='', pts=3, short=None, tip=None, think=None):
    return dict(h=h, intro=intro, fields=[f for f in fields if f], cls=cls, pts=pts, short=short or h, tip=tip, think=think)

def _tips(body, tip):
    if not tip: return body
    t = H.escape(tip, quote=True)
    return re.sub(r'(<(?:input|select|textarea)[^>]*?data-(?:ans|min)="[^"]*"[^>]*?)(/?>)', lambda m: m.group(1) + ('' if 'data-tip=' in m.group(1) else f' data-tip="{t}"') + m.group(2), body)

def sheet(slug, title, blatt, u, book, sdg, mission, goal, tasks, eco, done):
    """book: '… S. 33–39 · eigene Aufgaben …' – der Teil vor ' · ' wird zum Tipp"""
    k = K()
    tipdef = 'Tipp: Lies noch mal den Infokasten und im Buch „' + BK + '“, ' + book.split(' · ')[0].replace(BK + ', ', '') + '.'
    out = [f'<!--meta\ntitle: {title}\nblatt: {blatt}\nlf: {LFN[u]}\nbook: {book}\nsdg: {sdg}\n-->',
           f'<div class="card mission">\n  <div class="kicker">Deine Mission <button class="speak no-print" type="button">🔊 Vorlesen</button></div>\n  <p>{mission}</p>\n</div>',
           f'<div class="card goal">\n  <div class="kicker">Dein Ziel heute</div>\n  <p>{goal}</p>\n</div>']
    for i, t in enumerate(tasks, 1):
        cls = ('card ' + t['cls']).strip()
        body = _tips('\n  '.join(f(k) for f in t['fields']), t.get('tip') or tipdef)
        intro = f'\n  <p>{t["intro"]}</p>' if t['intro'] else ''
        think = ''
        if t.get('think'):
            think = '\n  <div class="think no-print" hidden><div class="kicker">Hast du an … gedacht?</div>' + ''.join(f'<label class="check"><input type="checkbox"><span>{x}</span></label>' for x in t['think']) + '</div>'
        out.append(f'<div class="{cls}">\n  <h2><span class="n">{i}</span> {t["h"]}</h2>{intro}\n  {body}{think}\n</div>')
    n = len(tasks) + 1
    board = '\n  '.join(f'<div class="task" data-task="a{j}" data-pts="{t["pts"]}"><span class="pts">{t["pts"]}</span><span class="txt">{t["short"]}</span>{STATE}</div>' for j, t in enumerate(tasks, 1))
    out.append(f'<div class="card sprint">\n  <h2><span class="n">{n}</span> Mein Mini-Board</h2>\n  <p class="muted">Tippe bei jeder Aufgabe den Stand an: Offen → In Arbeit → Erledigt.</p>\n  {board}\n  <div class="progress"><i id="bar"></i></div><small id="barlbl"></small>\n</div>')
    out.append(f'<div class="card eco">\n  <div class="kicker">Nachhaltig gedacht</div>\n  <p>{eco}</p>\n</div>')
    d = '\n  '.join(f'<label class="check"><input type="checkbox" data-k="d{j}"><span>{x}</span></label>' for j, x in enumerate(done, 1))
    out.append(f'<div class="card done">\n  <div class="kicker">Fertig, wenn …</div>\n  {d}\n</div>')
    (CONTENT / f'{slug}.html').write_text('\n\n'.join(out) + '\n', encoding='utf-8')

def ki(frage):
    return task('KI-Check (Wahlaufgabe)', f'{V("Frag")} eine KI: „{frage}“ {V("Vergleiche")} die Antwort mit deinem Blatt und dem Buch.',
                ta('Was stimmt? Was fehlt? Was passt nicht zu unserem Unterricht oder zu unserer nachhaltigen Schülerfirma?', mn=15), pts=1, short='KI-Check')

def buch(pages, items, de_short=False):
    """Lesen im Buch: items = [(Thema, Seite)]"""
    return task('Lies im Buch', f'{V("Lies")} im Buch „{BK}“ {pages}. {V("Hake ab")}, was du gelesen hast.',
                *[chk(f'{t} (S. {s})') for t, s in items], ta('Das war neu für mich:', mn=5 if de_short else 8), pts=2 if de_short else 3, short=f'Buch {pages}')

def mc(q, right, *wrong, tk=''):
    return dict(type='mc', q=q, options=[right, *wrong], correct=0, ref='', tk=tk)

def test(slug, tid, prefix, title, u, ref, questions, talks, praxis, nMc=12, minutes=None):
    for q in questions:
        assert q['tk'] in talks, (slug, q['q'], q['tk'])
        assert len(set(q['options'])) == len(q['options']), q['q']
        if not q['ref']: q['ref'] = ref
    assert sum(q['type'] == 'mc' for q in questions) >= nMc + 3, (slug, len(questions))
    t = dict(id=tid, prefix=prefix, title=f'Lerncheck {FN} {title}', lf=LFN[u], minutes=minutes or CFG['lcmin'], nMc=nMc, nNum=0,
             book=ref, iservTitle=f'{SHORT} · {FN} · Lerncheck {title} (NaSch13)',
             talks={k: dict(t=v[0], k=v[1]) for k, v in talks.items()}, praxis=dict(t=praxis[0], k=praxis[1]),
             questions=questions)
    (CONTENT / f'{slug}-test.json').write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding='utf-8')

PP = '<option></option>' + ''.join(f'<option>{x}</option>' for x in (1, 2, 3, 5, 8, 13))

def sprint_sheet(u, title, goal_u, items, weeks=4, eco=''):
    """Sprint-Blatt je Einheit, Scrum als Einzelarbeit"""
    rows = '\n    '.join(f'<tr><td><b>{c}</b> {t}</td><td><select data-k="p{i}" class="pp">{PP}</select></td></tr>' for i, (c, t) in enumerate(items, 1))
    bd = '\n    '.join(f'<div><label>{"Start" if w == 0 else f"Wo {w}"}</label><input type="number" inputmode="numeric" data-k="bd{w}" data-bd="{w}"></div>' for w in range(weeks + 1))
    out = [f'<!--meta\ntitle: Sprint {title}\nblatt: Sprint-Blatt Einheit {u}\nlf: {LFN[u]}\nbook: {BK}, S. {PAGES[u][0]}–{PAGES[u][1]} · Scrum nach Startblatt\nsdg: SDG 4 Hochwertige Bildung\n-->',
      f'<div class="card mission">\n  <div class="kicker">Neuer Sprint <button class="speak no-print" type="button">🔊 Vorlesen</button></div>\n  <p>Eine neue Einheit beginnt. Du planst sie <b>allein</b> wie eine Gründerin oder ein Gründer: Ziel festlegen, Aufgaben schätzen, jede Woche den Burndown eintragen, am Ende zurückschauen.</p>\n</div>',
      f'<div class="card goal">\n  <div class="kicker">Ziel der Einheit</div>\n  <p>{goal_u}</p>\n</div>',
      f'<div class="card">\n  <h2><span class="n">1</span> Mein Sprint-Ziel</h2>\n  <p>{V("Schreib")} in einem Satz, was du am Ende dieser Einheit können oder wissen willst.</p>\n  <textarea data-k="ziel" placeholder="Am Ende weiß ich, …"></textarea>\n  <label class="f">Das interessiert mich am meisten:</label>\n  <input type="text" data-k="freu">\n</div>',
      f'<div class="card sprint">\n  <h2><span class="n">2</span> Mein Backlog schätzen</h2>\n  <p>{V("Schätze")} jede Aufgabe mit Punkten: 1 = schnell erledigt, 13 = sehr viel Arbeit. Die Summe ist dein Startwert.</p>\n  <table class="t">\n    <tr><th>Aufgabe</th><th>Punkte</th></tr>\n    {rows}\n    <tr><th>Summe</th><th><span id="psum">0</span> Punkte</th></tr>\n  </table>\n</div>',
      f'<div class="card">\n  <h2><span class="n">3</span> Burndown jede Woche</h2>\n  <p>{V("Trag")} bei „Start“ deine Summe ein. {V("Trag")} jede Woche ein, wie viele Punkte noch offen sind. Liegt deine Linie über der gestrichelten Linie, hol dir rechtzeitig Hilfe.</p>\n  <div class="bd-grid" data-burndown>\n    {bd}\n  </div>\n  <div id="bd-chart"></div>\n</div>',
      f'<div class="card">\n  <h2><span class="n">4</span> Meine Tagesnotiz (jede Woche, 1 Minute)</h2>\n  <label class="f">Das habe ich geschafft:</label>\n  <textarea data-k="su1"></textarea>\n  <label class="f">Das mache ich als Nächstes:</label>\n  <textarea data-k="su2"></textarea>\n  <label class="f">Das hält mich auf. Wer kann helfen?</label>\n  <textarea data-k="su3"></textarea>\n</div>',
      f'<div class="card proof">\n  <h2><span class="n">5</span> Mein Rückblick am Ende</h2>\n  <label class="f">👍 Das lief gut:</label>\n  <textarea data-k="r1"></textarea>\n  <label class="f">🔧 Das mache ich nächstes Mal anders:</label>\n  <textarea data-k="r2"></textarea>\n  <label class="f">⭐ Habe ich mein Ziel erreicht?</label>\n  <select data-k="r3"><option></option><option>ja</option><option>teilweise</option><option>noch nicht</option></select>\n  <label class="f">Bestätigt von (Kürzel der Lehrkraft)</label>\n  <input type="text" data-k="kz" placeholder="Kürzel">\n</div>',
      f'<div class="card eco">\n  <div class="kicker">Nachhaltig gedacht</div>\n  <p>{eco or "Wer seine Arbeit plant, spart Zeit und Nerven und kann besser mitreden (SDG 4)."}</p>\n</div>']
    (CONTENT / f'{PFX}{u}00-1.html').write_text('\n\n'.join(out) + '\n', encoding='utf-8')

def plan_sheet(u, title, goal_u, items, eco=''):
    """BES: einfacher Plan statt Burndown"""
    rows = '\n  '.join(f'<label class="check"><input type="checkbox" data-k="p{i}"><span><b>{c}</b> {t}</span></label>' for i, (c, t) in enumerate(items, 1))
    out = [f'<!--meta\ntitle: Mein Plan: {title}\nblatt: Plan Einheit {u}\nlf: {LFN[u]}\nbook: {BK}, S. {PAGES[u][0]}–{PAGES[u][1]}\nsdg: SDG 4 Hochwertige Bildung\n-->',
      f'<div class="card mission">\n  <div class="kicker">Neue Einheit <button class="speak no-print" type="button">🔊 Vorlesen</button></div>\n  <p>Eine neue Einheit beginnt. Du planst sie allein. Jede Woche hakst du ab, was du geschafft hast.</p>\n</div>',
      f'<div class="card goal">\n  <div class="kicker">Ziel der Einheit</div>\n  <p>{goal_u}</p>\n</div>',
      f'<div class="card">\n  <h2><span class="n">1</span> Mein Ziel</h2>\n  <p>{V("Wähle")} dein Ziel.</p>\n  <select data-k="ziel"><option></option><option>Ich will das Blatt ganz schaffen.</option><option>Ich will den Mini-Lerncheck bestehen.</option><option>Ich will jede Stunde da sein und mitmachen.</option><option>Ich will im Fach sicherer werden.</option></select>\n</div>',
      f'<div class="card sprint">\n  <h2><span class="n">2</span> Meine Aufgaben</h2>\n  <p>{V("Hake ab")}, was du geschafft hast.</p>\n  {rows}\n</div>',
      f'<div class="card">\n  <h2><span class="n">3</span> Jede Woche kurz notieren</h2>\n  <label class="f">Das habe ich geschafft:</label>\n  <input type="text" data-k="su1">\n  <label class="f">Dabei brauche ich Hilfe:</label>\n  <input type="text" data-k="su3">\n</div>',
      f'<div class="card proof">\n  <h2><span class="n">4</span> Rückblick</h2>\n  <label class="f">Wie lief es für mich?</label>\n  <select data-k="r1"><option></option><option>😀 gut</option><option>🙂 okay</option><option>😕 schwer</option></select>\n  <label class="f">Das weiß ich jetzt:</label>\n  <input type="text" data-k="r2">\n  <label class="f">Bestätigt von (Kürzel der Lehrkraft)</label>\n  <input type="text" data-k="kz" placeholder="Kürzel">\n</div>',
      f'<div class="card eco">\n  <div class="kicker">Nachhaltig gedacht</div>\n  <p>{eco or "Wer regelmäßig kommt und plant, hat später bessere Chancen auf eine Ausbildung (SDG 4)."}</p>\n</div>']
    (CONTENT / f'{PFX}{u}00-1.html').write_text('\n\n'.join(out) + '\n', encoding='utf-8')
