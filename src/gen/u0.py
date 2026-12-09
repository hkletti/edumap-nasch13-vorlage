from sg import *

def build():
    sheet(f'{PFX}001-1', f'So arbeiten wir in {FN}', f'Start · Scrum und {FN}', 0, f'{BK}, Inhaltsverzeichnis · eigene Aufgaben', 'SDG 4 Hochwertige Bildung',
        f'Unsere <b>nachhaltige Schülerfirma NaSch13</b> arbeitet wie ein Startup. Auch in {FN} arbeitest du in <b>Sprints</b>: allein, mit Plan, Mini-Board und Rückblick.',
        'Am Ende kennst du die Scrum-Wörter, weißt, wie die Blätter funktionieren, und hast dein Ziel für das Schuljahr.',
        [task('Scrum-Wörter', f'{V("Ordne")} jedem Wort die richtige Erklärung {V("zu")}.',
              assign(['Backlog', 'Sprint', 'Tagesnotiz', 'Mini-Board', 'Burndown', 'Rückblick (Retro)'],
                     ['Liste mit allen Aufgaben', 'Arbeitsabschnitt von einigen Wochen', 'kurz notieren: geschafft, als Nächstes, was hält mich auf', 'Offen – In Arbeit – Erledigt', 'Linie: Wie viele Punkte sind noch offen?', 'Was lief gut, was mache ich besser?'],
                     ('Wort', 'Erklärung')), pts=2, short='Scrum-Wörter'),
         task('So funktioniert ein Blatt', f'{V("Lies")} den Kasten. {V("Entscheide")} dann: richtig oder falsch?',
              info('Blätter und Lerncheck', 'Die Blätter sind zum Üben. Sie zeigen dir sofort ✓ oder ✗, aber nie die Lösung. Du gibst sie <b>nicht</b> ab und bekommst <b>keinen Code</b>. Am Ende jeder Einheit kommt ein <b>Lerncheck</b>. Nur dort bekommst du einen Code, und nur den Code gibst du in IServ ab.'),
              tf(['Ein Blatt zeigt mir die richtige Lösung.', 'Für ein Blatt bekomme ich einen Code.', 'Im Lerncheck bekomme ich einen Code.', 'Den Code gebe ich in IServ ab.'],
                 ['falsch', 'falsch', 'richtig', 'richtig']), pts=2),
         task(f'Mein Ziel für {FN}', f'{V("Schreib")} dein Ziel für dieses Schuljahr.',
              ta(f'Mein Ziel in {FN}:', 'Ich will …', mn=6), kuerzel(), cls='proof', pts=3)],
        'Wer weiß, wie er lernt, lernt leichter und kann später besser mitreden (SDG 4).',
        ['du kennst die 6 Scrum-Wörter,', 'du weißt, wann es einen Code gibt,', 'dein Ziel ist bestätigt.'])
