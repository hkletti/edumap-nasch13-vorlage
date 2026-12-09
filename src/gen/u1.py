"""BEISPIEL-Einheit. Zeigt alle Bausteine. Für das eigene Fach ersetzen (Themen, Aufgaben, Fragen)."""
from sg import *
U = 1
R = f'{BK}, S. 1–10'

def build():
    sprint_sheet(U, 'Einheit 1: Gut präsentieren', 'Du kannst einen kurzen Vortrag planen, frei sprechen und fair Feedback geben.',
        [(f'{CP}1-01', 'Vortrag planen'), (f'{CP}1-02', 'Frei sprechen'), (f'{CP}1-03', 'Feedback geben'), ('LC', 'Lerncheck Einheit 1')])

    sheet(f'{PFX}101-1', 'Mein Vortrag hat einen Plan', 'Blatt 1 · Planen', U, f'{R} · eigene Aufgaben', 'SDG 4 Hochwertige Bildung',
        'Am Tag der offenen Tür stellt unsere <b>nachhaltige Schülerfirma</b> ihre Kaffeebar vor. Mia soll zwei Minuten sprechen. Sie fragt: „Womit fange ich bloß an?“',
        'Am Ende kannst du einen Kurzvortrag in Einstieg, Hauptteil und Schluss gliedern.',
        [task('Die drei Teile', f'{V("Lies")} den Kasten. {V("Ordne")} dann jeden Satz dem richtigen Teil {V("zu")}.',
              info('Einstieg – Hauptteil – Schluss', 'Der <b>Einstieg</b> weckt Interesse (Frage, Bild, kurze Geschichte). Der <b>Hauptteil</b> bringt 2–3 Punkte, jeder mit Beispiel. Der <b>Schluss</b> fasst zusammen und sagt Danke.'),
              assign(['Wer von euch trinkt morgens Kaffee?', 'Unser Kaffee ist fair gehandelt. Beispiel: …', 'Wir spülen Becher statt Einweg zu nutzen.', 'Kurz gesagt: fair, regional, ohne Müll. Danke!'],
                     ['Einstieg', 'Hauptteil', 'Hauptteil', 'Schluss'], ('Satz', 'Teil')), pts=2),
         task('Was passt?', f'{V("Wähle")} die beste Antwort.',
              sel('Wie viele Hauptpunkte passen in zwei Minuten?', ['2 bis 3', '1', '8 bis 10', 'so viele wie möglich']),
              sel('Was gehört auf einen Stichwortzettel?', ['einzelne Schlüsselwörter', 'ganze Sätze', 'der ganze Text', 'nichts']), pts=2),
         task('Mein Plan', f'{V("Schreib")} für Mias Vortrag einen Einstieg und zwei Hauptpunkte.',
              ta('Einstieg:', mn=6), ta('Hauptpunkte:', mn=8, terms='Kaffee|Kaffeebar|Becher|fair'), kuerzel(), cls='proof', pts=4,
              think=['eine Frage oder ein Bild als Einstieg', 'zwei Punkte mit Beispiel', 'passt in zwei Minuten'])],
        'Wer gut erklären kann, überzeugt andere von guten Ideen, zum Beispiel von weniger Müll (SDG 4, SDG 12).',
        ['du kennst die drei Teile,', 'Aufgaben 1–2 sind grün,', 'dein Plan ist bestätigt.'])

    sheet(f'{PFX}101-2', 'Frei sprechen', 'Blatt 2 · Sprechen', U, f'{R} · eigene Aufgaben', 'SDG 4 Hochwertige Bildung',
        'Mia ist aufgeregt. Ihr Teamkollege Jonas sagt: „Schau die Leute an und sprich langsam. Dann klappt das.“',
        'Am Ende kennst du fünf Tipps für freies Sprechen und kannst sie anwenden.',
        [task('Tipps fürs Sprechen', f'{V("Entscheide")}: richtig oder falsch?',
              tf(['Ich schaue die Zuhörenden an.', 'Ich lese alles vom Zettel ab.', 'Ich mache nach wichtigen Punkten eine kurze Pause.', 'Ich spreche so schnell wie möglich.'],
                 ['richtig', 'falsch', 'richtig', 'falsch']), pts=2),
         task('Fachwort', f'{V("Schreib")} das Wort in das Feld.',
              inp('Wenn ich die Leute anschaue, halte ich …', 'zwei Wörter', ans=['Blickkontakt', 'Augenkontakt']), pts=1),
         task('Üben', f'{V("Übe")} deinen Einstieg dreimal laut. {V("Hake ab")}, was geklappt hat.',
              chk('langsam gesprochen'), chk('Blickkontakt gehalten'), chk('höchstens auf den Zettel geschaut'), pts=2)],
        'Mut zum Sprechen hilft in der Ausbildung und im Leben (SDG 4).',
        ['du kennst die Tipps,', 'Aufgaben 1–2 sind grün,', 'du hast laut geübt.'])

    sheet(f'{PFX}101-3', 'Fair Feedback geben', 'Blatt 3 · Feedback', U, f'{R} · eigene Aufgaben', 'SDG 4 Hochwertige Bildung',
        'Nach Mias Vortrag soll das Team Feedback geben. Jonas sagt nur: „War schlecht.“ Mia ist traurig.',
        'Am Ende kannst du Feedback freundlich, genau und hilfreich formulieren.',
        [task('Gutes Feedback', f'{V("Wähle")} das bessere Feedback.',
              sel('Welches Feedback hilft Mia?', ['Dein Einstieg mit der Frage war gut. Sprich beim Hauptteil etwas langsamer.', 'War schlecht.', 'Alles super!', 'Keine Ahnung.']), pts=1),
         task('Ich-Botschaft', f'{V("Schreib")} ein Feedback zu Mias Vortrag mit einem Lob und einem Tipp.',
              ta('Mein Feedback:', mn=12, terms='ich|mir'), kuerzel(), cls='proof', pts=3,
              think=['zuerst etwas Gutes', 'dann ein konkreter Tipp', 'freundlich mit „ich“'])],
        'Faires Feedback macht Teams stark, auch in unserer nachhaltigen Schülerfirma (SDG 4).',
        ['Aufgabe 1 ist grün,', 'dein Feedback ist bestätigt.'])

    test(f'{PFX}101', f'{CP}1', 'BPRA', 'Einheit 1 Gut präsentieren', U, R, [
        mc('Welche drei Teile hat ein Vortrag?', 'Einstieg, Hauptteil, Schluss', 'Anfang, Pause, Ende', 'Frage, Antwort, Frage', 'Titel, Bild, Danke', tk='plan'),
        mc('Wozu dient der Einstieg?', 'Er weckt Interesse.', 'Er wiederholt alles.', 'Er sagt nur Danke.', 'Er ist unwichtig.', tk='plan'),
        mc('Was steht auf einem guten Stichwortzettel?', 'Schlüsselwörter', 'der ganze Text', 'gar nichts', 'nur Bilder von Katzen', tk='plan'),
        mc('Wie viele Hauptpunkte passen in einen Zwei-Minuten-Vortrag?', '2 bis 3', '10', '1 Satz', '20', tk='plan'),
        mc('Was gehört in den Schluss?', 'eine kurze Zusammenfassung', 'ein ganz neues Thema', 'eine lange Liste', 'nichts', tk='plan'),
        mc('Wohin schaust du beim Sprechen?', 'zu den Zuhörenden', 'auf den Boden', 'nur auf den Zettel', 'aus dem Fenster', tk='talk'),
        mc('Wie sprichst du am besten?', 'langsam und deutlich', 'sehr schnell', 'ganz leise', 'ohne Pausen', tk='talk'),
        mc('Was hilft gegen Aufregung?', 'vorher laut üben', 'gar nicht üben', 'alles ablesen', 'schneller sprechen', tk='talk'),
        mc('Wann machst du eine kurze Pause?', 'nach einem wichtigen Punkt', 'mitten im Wort', 'nie', 'nach jedem Wort', tk='talk'),
        mc('Was ist Blickkontakt?', 'die Leute anschauen', 'die Augen schließen', 'auf das Handy schauen', 'an die Decke schauen', tk='talk'),
        mc('Welches Feedback ist hilfreich?', 'ein Lob und ein konkreter Tipp', '„War schlecht.“', '„Egal.“', 'nur Kritik', tk='fb'),
        mc('Womit beginnt gutes Feedback?', 'mit etwas Positivem', 'mit einem Fehler', 'mit einem Witz über die Person', 'mit einer Note', tk='fb'),
        mc('Was ist eine Ich-Botschaft?', '„Mir hat dein Beispiel gefallen.“', '„Du kannst das nicht.“', '„Alle fanden es doof.“', '„Man macht das so nicht.“', tk='fb'),
        mc('Warum soll ein Tipp konkret sein?', 'damit man weiß, was man ändern kann', 'damit er länger ist', 'damit er streng klingt', 'damit niemand ihn versteht', tk='fb'),
        mc('Was zeigt ein gutes Beispiel im Hauptteil?', 'dass der Punkt im Alltag passt', 'dass man viel weiß', 'dass der Vortrag länger wird', 'nichts', tk='nach'),
        mc('Warum spülen wir an der Kaffeebar Becher statt Einweg zu nutzen?', 'weniger Müll', 'mehr Müll', 'es ist schneller', 'es ist Pflicht', tk='nach'),
    ], {'plan': ('Einen Vortrag planen', ['nennt die drei Teile', 'erklärt den Einstieg', 'nennt 2–3 Hauptpunkte', 'zeigt einen Stichwortzettel']),
        'talk': ('Frei sprechen', ['spricht langsam und deutlich', 'hält Blickkontakt', 'macht Pausen', 'liest nicht ab']),
        'fb': ('Feedback geben', ['beginnt mit einem Lob', 'gibt einen konkreten Tipp', 'nutzt eine Ich-Botschaft', 'bleibt freundlich']),
        'nach': ('Ein Beispiel aus der nachhaltigen Schülerfirma', ['nennt ein Beispiel', 'erklärt, warum es nachhaltig ist', 'passt zum Thema', 'spricht frei'])},
        ('Unsere nachhaltige Schülerfirma in 1 Minute vorstellen', ['was wir machen', 'was daran nachhaltig ist', 'was ich dort tue', 'ein klarer Schluss']))
