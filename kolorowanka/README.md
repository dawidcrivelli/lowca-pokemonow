# Kolorowanka

Własne pliki: kolorowe do `kolor/`, czarno-białe z Gemini do `kontury/`, pod tą samą nazwą. Obrazki i PDF-y zostają poza repo. Postęp: `index.html` (kolor obok kontur).

Kolorowe skany (734×1024) z images.pokemontcg.io:

```sh
cd kolorowanka/kolor && U=https://images.pokemontcg.io
for i in 1 2 3 4; do curl -fsSL -o pikachu-v-union-$i.png $U/swshp/SWSH$((138+i))_hires.png; done
curl -fsSL -o raichu-v.png $U/swsh9/45_hires.png; curl -fsSL -o mewtwo-v.png $U/pgo/30_hires.png; curl -fsSL -o mewtwo-gx.png $U/sm115/31_hires.png
```

Gemini, przykładowe polecenie: „Zamień tę kartę w kolorowankę dla dzieci: czarne, wyraźne kontury na białym tle, bez cieniowania i szarości, zachowaj napisy, ramkę i proporcje karty”.

| karta | zestaw, numer | plik | inne wersje |
|---|---|---|---|
| Pikachu V-UNION (4 części, do Gemini w całości) | SWSH Black Star Promos SWSH139–142 | `pikachu-v-union.png` → `-1.png` … `-4.png` | — |
| Raichu V | Brilliant Stars 045 | `raichu-v.png` | full art: Brilliant Stars 158 |
| Mewtwo V | Pokémon GO 030 | `mewtwo-v.png` | full art: Pokémon GO 072; promo SWSH223, SWSH229 |
| Mewtwo GX | Hidden Fates 31 | `mewtwo-gx.png` | Shining Legends 39, 72, 76, 78; promo SM196; Shiny Vault SV59 |
| Charizard V | Brilliant Stars 017 | `charizard-v.png` | — |
| Mewtwo ex | Paradox Rift 058 | `mewtwo-ex.png` | — |

Woda (`woda.txt`, 2 strony A4):

| karta | zestaw, numer | plik |
|---|---|---|
| Gyarados V-UNION (z Gemini, nie ma takiej karty) | — | `gyarados-v-union.jpeg` → `-1.png` … `-4.png` |
| Greninja V-UNION | SWSH Black Star Promos SWSH155–158 | `greninja-v-union.jpeg` → `-1.png` … `-4.png` |
| Psyduck (Illustration Rare) | 151 175 | `psyduck-151.png` |
| Misty's Psyduck (Illustration Rare) | Destined Rivals 193 | `psyduck-misty.png` |
| Psyduck | Evolving Skies 024 | `psyduck-es.png` |
| Slowpoke & Psyduck GX | Unified Minds 35 | `slowpoke-psyduck-gx.png` |
| Blastoise ex | 151 009 | `blastoise-ex.png` |
| Blastoise V | SWSH Black Star Promos SWSH101 | `blastoise-v.png` |
| Kyogre V | Crown Zenith 037 | `kyogre-v.png` |
| Suicune V | Evolving Skies 031 | `suicune-v.png` |
| Lapras V | Sword & Shield 049 | `lapras-v.png` |
| Vaporeon V | SWSH Black Star Promos SWSH150 | `vaporeon-v.png` |

V-UNION w całości: sklej 4 części w jeden obraz dla Gemini, kontur z Gemini potnij z powrotem na 4:

```sh
python3 tools/vunion.py join kolorowanka/kolor/pikachu-v-union.png       # ← -1…-4.png
python3 tools/vunion.py split kolorowanka/kontury/pikachu-v-union.jpeg   # → -1…-4.png
```

Druk (z katalogu głównego repo, w skali 100 %):

```sh
python3 tools/print_cards.py kolorowanka/a4.txt -o kolorowanka/a4.pdf   # wszystkie 9 na jednej A4, prawdziwy rozmiar + linijki
python3 tools/print_cards.py kolorowanka/woda.txt -o kolorowanka/woda.pdf   # woda: 18 kart na 2 stronach A4
```

Pliki: PNG (8 bit, bez przeplotu) albo JPG/JPEG (rozszerzenie w liście jak w pliku), proporcje karty 63:88 — inne zostaną rozciągnięte.
