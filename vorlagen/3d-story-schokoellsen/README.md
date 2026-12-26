# 3D-Story-Stil (Klötzchen-Figuren, Three.js)
1. `npm i three @fontsource/fredoka`, Qwen3-TTS nach `base/` laden und `stimme_referenz.wav` dazulegen (siehe `gratis-stimme` auf Branch claude/bold-darwin-4r674s).
2. Text in `lines.json` (Zeile 0 = Text der Referenz), dann `sprechen.py stimme_referenz.wav 0 2` und `... 1 2`.
3. `ton.py` baut Stimme und `timing.json`. `node r.js 360 stills 0,100,200` macht Testbilder und zeigt die Schnittzeiten (als `cuts.json` speichern).
4. `sfx.py` baut `mix.wav`. `node r.js 1080 part K 4 <Bilder>` rendert Teil K (0 bis 3), danach mit ffmpeg zusammenfügen.
