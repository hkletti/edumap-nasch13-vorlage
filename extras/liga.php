<?php
/* NaSch13 · Großkirschig-Liga: gemeinsame Bestenliste für alle Fächer.
   Hochladen z. B. nach https://<deine-domain>/nasch13/liga.php (PHP 7.4 oder neuer).
   Daneben legt das Skript selbst die Datei liga-daten.json an (Ordner muss beschreibbar sein).
   Gespeichert werden nur: Spitzname (als Nummern), Fach, Spiel, Punkte. Keine IP-Adressen. */
// Seiten, die mitspielen dürfen (je Lehrkraft ihre GitHub-Pages-Adresse)
$SEITEN = ['https://DEIN-NAME.github.io'];
$o = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : '';
if (in_array($o, $SEITEN, true)) { header('Access-Control-Allow-Origin: ' . $o); header('Vary: Origin'); }
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

$DATEI = __DIR__ . '/liga-daten.json';
$CAP = ['fall' => 99999, 'schlange' => 5000, 'feld' => 1000];
$FAECHER = ['NaSch13', 'Beispiel'];   // eigene Fachnamen eintragen, genau wie fach_name in src/config.json
$NA = 12; $NT = 16;   // Anzahl Adjektive / Tiere wie in kirsche.js

function lesen($d) { $j = @json_decode(@file_get_contents($d), true); return is_array($j) ? $j : []; }
function top($daten, $CAP) {
  $out = ['gesamt' => []]; $sum = [];
  foreach ($CAP as $g => $c) {
    $l = isset($daten[$g]) ? array_values($daten[$g]) : [];
    usort($l, function ($a, $b) { return $b['s'] - $a['s']; });
    $out[$g] = array_slice($l, 0, 10);
    foreach ($l as $e) { $k = implode('-', $e['n']); if (!isset($sum[$k])) $sum[$k] = ['n' => $e['n'], 's' => 0, 'f' => $e['f']]; $sum[$k]['s'] += $e['s']; }
  }
  $sum = array_values($sum); usort($sum, function ($a, $b) { return $b['s'] - $a['s']; });
  $out['gesamt'] = array_slice($sum, 0, 10);
  return $out;
}

$a = isset($_GET['a']) ? $_GET['a'] : 'top';
if ($a === 'add' && $_SERVER['REQUEST_METHOD'] === 'POST') {
  $raw = file_get_contents('php://input', false, null, 0, 500);
  $in = json_decode($raw, true);
  $g = isset($in['g']) ? $in['g'] : ''; $s = isset($in['s']) ? (int)$in['s'] : -1; $n = isset($in['n']) ? $in['n'] : null;
  $f = in_array(isset($in['f']) ? $in['f'] : '', $FAECHER, true) ? $in['f'] : 'NaSch13';
  if (!isset($CAP[$g]) || $s < 1 || $s > $CAP[$g] || !is_array($n) || count($n) !== 3) { http_response_code(400); exit('{"ok":false}'); }
  $n = [(int)$n[0], (int)$n[1], (int)$n[2]];
  if ($n[0] < 0 || $n[0] >= $NA || $n[1] < 0 || $n[1] >= $NT || $n[2] < 10 || $n[2] > 99) { http_response_code(400); exit('{"ok":false}'); }
  $fp = fopen($DATEI, 'c+'); if (!$fp || !flock($fp, LOCK_EX)) { http_response_code(500); exit('{"ok":false}'); }
  $daten = json_decode(stream_get_contents($fp), true); if (!is_array($daten)) $daten = [];
  $k = implode('-', $n);
  // je Spitzname und Spiel nur der beste Wert
  if (!isset($daten[$g][$k]) || $daten[$g][$k]['s'] < $s) $daten[$g][$k] = ['n' => $n, 's' => $s, 'f' => $f, 'd' => date('Y-m-d')];
  // höchstens 500 Einträge je Spiel behalten
  if (count($daten[$g]) > 500) { uasort($daten[$g], function ($a, $b) { return $b['s'] - $a['s']; }); $daten[$g] = array_slice($daten[$g], 0, 500, true); }
  ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($daten, JSON_UNESCAPED_UNICODE)); fflush($fp); flock($fp, LOCK_UN); fclose($fp);
  exit('{"ok":true}');
}
echo json_encode(top(lesen($DATEI), $CAP), JSON_UNESCAPED_UNICODE);
