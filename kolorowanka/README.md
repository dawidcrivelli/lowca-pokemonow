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

V-UNION w całości: sklej 4 części w jeden obraz dla Gemini, kontur z Gemini potnij z powrotem na 4:

```sh
python3 tools/vunion.py join kolorowanka/kolor/pikachu-v-union.png       # ← -1…-4.png
python3 tools/vunion.py split kolorowanka/kontury/pikachu-v-union.jpeg   # → -1…-4.png
```

Druk (z katalogu głównego repo, w skali 100 %):

```sh
python3 tools/print_cards.py kolorowanka/a4.txt --no-lines -o kolorowanka/a4.pdf   # wszystkie 9 na jednej A4, prawdziwy rozmiar + linijki
python3 tools/print_cards.py kolorowanka/karty.txt --cols 1 --rows 1 --scale 3 --no-lines -o kolorowanka/karty.pdf
python3 tools/print_cards.py kolorowanka/pikachu-v-union.txt --cols 2 --rows 2 --scale 1.5 --no-lines -o kolorowanka/pikachu-v-union.pdf
```

Pliki: PNG (8 bit, bez przeplotu) albo JPG/JPEG (rozszerzenie w liście jak w pliku), proporcje karty 63:88 — inne zostaną rozciągnięte.
