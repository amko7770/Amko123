# Vorlage mit Untertiteln und Musik

- `align.py`: fügt die Sätze zusammen, passt die Szenenzeiten an die neue Stimme an und baut die Untertitel (`SUB`) in `page.html` ein.
- `musik.py <sekunden> <ziel.wav>`: berechnet eigene Hintergrundmusik ohne fremde Rechte.
- Ton mischen: Stimme 1.0, Geräusche 0.45, Musik 0.22 mit `sidechaincompress` (wird leiser, wenn gesprochen wird), danach `loudnorm` auf -14 LUFS.
- Szenen sind auf 92 % verkleinert, damit unten Platz für die Untertitel ist (y = 1590).
- Länge immer über 60 Sekunden.
