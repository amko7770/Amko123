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

## Kandidat: ZONOS3-Mini (getestet am 28.12.2026)

Gewichte Apache 2.0, Code MIT, kann Deutsch und übernimmt unsere Referenzstimme. Läuft ohne Grafikkarte.
Ein Satz (3 s Ton) dauerte auf der freien CPU rund 5 s, samt Laden. Noch nicht in einem fertigen Video benutzt:
erst die Hörprobe mit der Qwen-Stimme vergleichen.

1. `git clone https://github.com/Zyphra/ZONOS3-Mini`, dann die Submodule `servers/ggml/ggml` und
   `third_party/zyphra-textnorm` holen.
2. In `servers/ggml`: `cmake -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j2` (braucht Rust).
3. `backbone-ptq.gguf`, `zac-keep2.gguf` und `spk-encoder.gguf` von Hugging Face `Zyphra/ZONOS3-Mini` nach `gguf/` laden (1,2 GB).
4. `./build/zonos3-cli gguf/backbone-ptq.gguf --tts "Text" aus.wav --clone stimme_referenz.wav --seed 1 --cpu`
