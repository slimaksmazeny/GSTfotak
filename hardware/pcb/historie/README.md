# Historie vývoje DPS „reFrame Power & Shutter I/O“

Finální verze je **v1.2** (o složku výš). Starší verze jsou tu jen jako doklad vývoje do dokumentace.

| Verze | Rozměr | Stav | Co se změnilo |
|---|---|---|---|
| v1.0 | 25 × 20 mm | ❌ 13 chyb DRC | první návrh (Gemini); cesty na B.Cu se křížily, GND zkratovala LED_ANODE na J2, SW_RAW vedla přes vývody C2 |
| v1.1 | 32 × 26 mm | opraveno | deska zvětšena, cesty přetrasovány bez křížení, popisky J1–J3 a montážní díry H1/H2 na roztečí 26 mm |
| **v1.2** | 32 × 26 mm | ✅ DRC 0 / 0 | dotaženo v KiCadu (Tomáš): knihovna reFrame_THT vedle projektu, Gerbery + vrtání, PDF dokumentace |

Soubory v1.0 a v1.1 jsou znovu vygenerované z kódu, který tehdy napsal Gemini (export chatu „Maturitní projekt – E-ink kamera na Panské“), 20. 12. 2026.
Otevřou se v KiCadu 8 (soubor `.kicad_pro`). Pouzdra jsou uložená přímo v `.kicad_pcb`.
