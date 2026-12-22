# Neueste Vorlage: Szenen hängen an Wörtern statt an Sekunden

1. `words.json` = `[[Wort, Startzeit], ...]` aus der ElevenLabs-Antwort oder von faster-whisper.
2. Figuren und Szenen in `sc.js` schreiben. Jede Szene startet bei ihrem Stichwort, `a('wort')` liefert die Zeit innerhalb der Szene.
3. `python3 build.py ../erklaervideo-dassler/page.html <sekunden>` baut Seite, Untertitel, Testzeiten und Geräusche. Die Stichwörter für Geräusche stehen am Ende von `build.py` und müssen zum Text passen.
   Als Quelle `../erklaervideo-dassler/page.html` nehmen, sie enthält die Grundfiguren.
4. `node r.js test`, dann `node r.js full 0..3 4` parallel. Mit `RNG='[[0,6.6]]'` nur Teile neu rendern.
5. In den ersten 2 Sekunden muss sich schon etwas bewegen.
