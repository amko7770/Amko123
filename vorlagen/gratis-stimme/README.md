# Gratis-Stimme (Qwen3-TTS, Apache 2.0)

Die Stimme wurde mit dem Modell VoiceDesign per Textbeschreibung entworfen und ahmt keine echte Person nach.
`stimme_referenz.wav` hält sie fest. Ihr Text ist die erste Zeile in `zeilen_beispiel.json`.

1. `python3 -m venv v && v/bin/pip install qwen-tts soundfile`
2. Modell `Qwen/Qwen3-TTS-12Hz-0.6B-Base` von Hugging Face nach `base/` laden (`HF_HUB_DISABLE_XET=1`).
3. Text satzweise in `lines.json` legen. Zeile 0 dient als Text der Referenz: Bei neuem Text in
   `sprechen.py` bei `ref_text` den Satz aus `zeilen_beispiel.json` fest eintragen. Jahreszahlen ausschreiben.
4. Zwei Teile parallel: `v/bin/python sprechen.py stimme_referenz.wav 0 2` und `... 1 2`.
   Dauer auf 4 CPU-Kernen: rund 3 Minuten für 1 Minute Ton.
5. Jeden Satz mit `pruefen.py` (faster-whisper) kontrollieren. Das Modell erzeugt selten Störlaute, dann neu sprechen.
