# Krimi-Stil (schwarz, rot, weiß)

Neuer Standard-Look: dunkler Hintergrund mit rotem Licht, Schattenfiguren, große Wörter genau zur Stimme,
Zähler, Kalender, Karten und Stempel. **Keine Hintergrundmusik**, nur Stimme und Geräusche.

## Neues Video bauen
1. Neuen Ordner neben `krimi/` anlegen, darin den Ordner `f/`.
2. Stimme als `voice.mp3` und Wortzeiten als `words.json` (`[["Wort", Sekunde], ...]`) ablegen.
   - ElevenLabs mit Wortzeiten: `python3 ../krimi/hole.py <generation_id> <Protokoll>`
   - ohne Wortzeiten: `python3 ../krimi/ohnezeit.py <generation_id> <Protokoll>` (braucht faster-whisper)
   - Gratis-Stimme: Sätze in `lines.json` (Zeile 0 = Text der Referenz), Pausen in `pausen.json`, dann
     `python ../krimi/sprechen.py <referenz.wav> <base> 0 2 ordner1 ordner2` und gleichzeitig mit `1 2`, danach im Ordner `python ../krimi/ton.py`.
     Beide Zahlen (0 und 1) sind nötig, sonst fehlt jeder zweite Satz.
3. `sc.js` schreiben. Erste Zeile `/*CFG {...} */`: `cut` = zusätzliche Schnitte, `hit` = Kamera-Schlag mit Knall,
   `tick` = Ticken `[Wort, Anzahl, Abstand, Versatz]`, `rise` = Spannungston `[von, bis]`. `wort@12` = Vorkommen ab Sekunde 12.
   Danach `SCW` = Liste aus `[Startwörter, (t,a)=>SVG]`; `a('wort')` gibt die Zeit des Wortes in der Szene.
4. `bash ../krimi/test.sh <Sekunden>` baut die Seite und `test.jpg` (braucht numpy, sonst `PY=/pfad/python`).
5. `bash ../krimi/fertig.sh <Sekunden> <ausgabe.mp4>` rendert in 4 Teilen, mischt und prüft.

`TX(t, y, [Start,'TEXT',Größe,Farbe], ...)` setzt mehrere Zeilen automatisch untereinander.

Länge = Ende der Stimme + etwa 1,5 Sekunden.

## Regeln, damit man dranbleibt
- Erster Satz: die verrückteste Aussage oder Frage. Das erste Bild ist schon fertig aufgebaut.
- Alle 2 bis 4 Sekunden ein neues Bild. Rot-Bilder nur für die stärksten Wörter.
- Wendung nach etwa zwei Dritteln, am Ende eine Frage.
- Umstrittenes als umstritten kennzeichnen.

## Fotos
Alte Fotos (gemeinfrei) können als `ph/name.jpg` (1080x1920) in den Videoordner und mit `P('name',t)` ins Bild.
`krimi/fotosuche.py` sucht bei Wikimedia Commons samt Lizenz. Langsam fragen, das Archiv bremst schnell (Fehler 429).

## TikTok-Shop-Video
`shop-boxhandschuhe/` ist ein Beispiel mit echtem Produktfoto: `cut.py <Foto>` stellt frei (Koordinaten anpassen), Ergebnis nach `ph/*.png`.
`ton.py` baut `voice.wav` und `words.json` aus der Gratis-Stimme. Für Werbung immer die Gratis-Stimme nehmen.
